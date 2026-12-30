import hashlib
import logging
import math
from dataclasses import dataclass
from pathlib import Path

import torch
from torch import nn
from torchvision import transforms
from transformers import ViTConfig, ViTForImageClassification

from .config import Settings

LOGGER = logging.getLogger(__name__)
CLASS_NAMES = ['glioma', 'meningioma', 'notumor', 'pituitary']
DISPLAY_LABELS = ['Glioma', 'Meningioma', 'No Tumor', 'Pituitary']
MODEL_FILES = {'vit': 'pretrained_vit_brain_mri.pth', 'cnn': 'custom_cnn_brain_mri.pth'}
MODEL_NAMES = {'vit': 'Pretrained ViT', 'cnn': 'Custom CNN'}


class ConvBlock(nn.Module):
    def __init__(self, in_channels, out_channels, dropout=0.0):
        super().__init__()
        self.block = nn.Sequential(
            nn.Conv2d(in_channels, out_channels, kernel_size=3, padding=1, bias=False),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_channels, out_channels, kernel_size=3, padding=1, bias=False),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=2),
            nn.Dropout2d(p=dropout) if dropout > 0 else nn.Identity(),
        )

    def forward(self, x):
        return self.block(x)


class CustomCNN(nn.Module):
    def __init__(self, num_classes):
        super().__init__()
        self.features = nn.Sequential(
            ConvBlock(3, 32, dropout=0.05),
            ConvBlock(32, 64, dropout=0.10),
            ConvBlock(64, 128, dropout=0.15),
            ConvBlock(128, 256, dropout=0.20),
        )
        self.pool = nn.AdaptiveAvgPool2d((1, 1))
        self.classifier = nn.Sequential(nn.Flatten(), nn.Dropout(p=0.40), nn.Linear(256, num_classes))

    def forward(self, x):
        x = self.features(x)
        x = self.pool(x)
        return self.classifier(x)


def validate_checkpoint(checkpoint: dict, model_id: str) -> None:
    required = {'model_name', 'state_dict', 'class_names', 'label2id', 'image_size', 'image_mean', 'image_std', 'seed'}
    if not isinstance(checkpoint, dict) or not required.issubset(checkpoint):
        raise ValueError('Checkpoint lengkap dan metadata diperlukan.')
    if checkpoint['class_names'] != CLASS_NAMES or checkpoint['label2id'] != dict(zip(CLASS_NAMES, range(4))):
        raise ValueError('Urutan kelas checkpoint tidak sesuai penelitian.')
    if checkpoint['image_size'] != 224:
        raise ValueError('Ukuran citra checkpoint harus 224.')
    for key in ('image_mean', 'image_std'):
        values = checkpoint[key]
        if not isinstance(values, (list, tuple)) or len(values) != 3:
            raise ValueError('Normalisasi checkpoint tidak valid.')
        if not all(isinstance(v, (int, float)) and math.isfinite(v) for v in values):
            raise ValueError('Normalisasi checkpoint tidak valid.')
    if any(v <= 0 for v in checkpoint['image_std']):
        raise ValueError('Standar deviasi checkpoint harus positif.')
    expected_name = 'CustomCNN' if model_id == 'cnn' else 'google/vit-base-patch16-224-in21k'
    if checkpoint['model_name'] != expected_name:
        raise ValueError('Arsitektur checkpoint tidak sesuai penelitian.')
    if model_id == 'vit' and checkpoint.get('vit_unfreeze_last_n') != 0:
        raise ValueError('Metadata frozen encoder ViT tidak sesuai penelitian.')
    if not isinstance(checkpoint['state_dict'], dict) or not checkpoint['state_dict']:
        raise ValueError('State dictionary kosong atau tidak valid.')


def make_transform(checkpoint):
    return transforms.Compose([
        transforms.Resize((checkpoint['image_size'], checkpoint['image_size'])),
        transforms.ToTensor(),
        transforms.Normalize(mean=checkpoint['image_mean'], std=checkpoint['image_std']),
    ])


@dataclass
class LoadedModel:
    network: nn.Module
    transform: transforms.Compose
    metadata: dict
    sha256: str


def load_model(path: Path, model_id: str, device: torch.device) -> LoadedModel:
    checkpoint = torch.load(path, map_location='cpu', weights_only=True)
    validate_checkpoint(checkpoint, model_id)
    if model_id == 'cnn':
        network = CustomCNN(num_classes=4)
    else:
        # ViT base dimensions match the notebook; weights come exclusively from the full checkpoint.
        config = ViTConfig(
            image_size=224, patch_size=16, num_channels=3, hidden_size=768,
            num_hidden_layers=12, num_attention_heads=12, intermediate_size=3072,
            hidden_act='gelu', hidden_dropout_prob=0.0, attention_probs_dropout_prob=0.0,
            layer_norm_eps=1e-12, qkv_bias=True, num_labels=4,
            label2id=checkpoint['label2id'], id2label=dict(enumerate(checkpoint['class_names'])),
        )
        config._attn_implementation = 'eager'
        network = ViTForImageClassification(config)
        for parameter in network.vit.parameters():
            parameter.requires_grad = False
    network.load_state_dict(checkpoint['state_dict'], strict=True)
    network.to(device).eval()
    metadata = {k: v for k, v in checkpoint.items() if k != 'state_dict'}
    with path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    return LoadedModel(network, make_transform(checkpoint), metadata, digest)


class ModelRegistry:
    def __init__(self, settings: Settings):
        self.settings = settings
        use_cuda = settings.device != 'cpu' and torch.cuda.is_available()
        self.device = torch.device('cuda' if use_cuda else 'cpu')
        self.models: dict[str, LoadedModel] = {}
        self.errors: dict[str, str] = {}

    def load(self):
        torch.set_num_threads(self.settings.torch_threads)
        for model_id, filename in MODEL_FILES.items():
            path = self.settings.checkpoint_dir / filename
            if not path.is_file():
                self.errors[model_id] = 'Checkpoint asli belum tersedia di backend/models.'
                continue
            try:
                self.models[model_id] = load_model(path, model_id, self.device)
            except Exception:
                LOGGER.exception('Gagal memuat model %s', model_id)
                self.errors[model_id] = 'Checkpoint gagal divalidasi atau dimuat. Periksa log backend.'
        if self.device.type == 'cuda' and len(self.models) != 2:
            LOGGER.warning('Pemuatan CUDA tidak lengkap; mencoba kedua checkpoint pada CPU.')
            self.models.clear()
            self.errors.clear()
            self.device = torch.device('cpu')
            torch.cuda.empty_cache()
            self.load()

    def status(self):
        return {
            model_id: {'loaded': model_id in self.models, 'error': self.errors.get(model_id)}
            for model_id in MODEL_FILES
        }
