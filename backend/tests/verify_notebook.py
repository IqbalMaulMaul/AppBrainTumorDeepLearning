"""Run notebook source functions independently of the API, without training or dataset download."""
import ast
import hashlib
import json
import platform
import sys
from contextlib import nullcontext
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
import torch
import transformers
from fastapi.testclient import TestClient
from PIL import Image
from torch import nn
from torchvision import transforms
from transformers import ViTConfig, ViTForImageClassification

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.config import Settings
from app.main import create_app

ROOT = Path(__file__).resolve().parents[2]
NOTEBOOK = ROOT / 'research/notebook/ProjectAkhir_DL_BrainTumor_CNN_vs_ViT.ipynb'


def notebook_nodes():
    wanted = {'ConvBlock', 'CustomCNN', 'model_logits', 'predict_single_image'}
    nodes = []
    for cell in json.loads(NOTEBOOK.read_text(encoding='utf-8'))['cells']:
        if cell['cell_type'] != 'code' or ''.join(cell['source']).startswith('%'):
            continue
        for node in ast.parse(''.join(cell['source'])).body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in wanted:
                nodes.append(node)
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'eval_transform' for t in node.targets):
                nodes.append(node)
    assert {node.name for node in nodes if isinstance(node, (ast.FunctionDef, ast.ClassDef))} == wanted
    return nodes


def main():
    samples = [ROOT / 'assets/demo_images' / name for name in ('sample_glioma.jpg', 'sample_pituitary.jpg')]
    records = []
    with TestClient(create_app(Settings(device='cpu'))) as client:
        assert client.get('/api/v1/health').json()['status'] == 'ok'
        for model_id, filename in [('cnn', 'custom_cnn_brain_mri.pth'), ('vit', 'pretrained_vit_brain_mri.pth')]:
            checkpoint = torch.load(ROOT / 'backend/models' / filename, map_location='cpu', weights_only=True)
            context = dict(torch=torch, nn=nn, Image=Image, Path=Path, pd=pd, np=np,
                           transforms=transforms, DEVICE=torch.device('cpu'), AMP_ENABLED=False,
                           nullcontext=nullcontext, class_names=checkpoint['class_names'],
                           IMAGE_SIZE=checkpoint['image_size'], IMAGE_MEAN=checkpoint['image_mean'], IMAGE_STD=checkpoint['image_std'])
            exec(compile(ast.Module(body=notebook_nodes(), type_ignores=[]), str(NOTEBOOK), 'exec'), context)
            if model_id == 'cnn':
                reference = context['CustomCNN'](num_classes=4)
            else:
                config = ViTConfig.from_json_file(str(ROOT / 'research/experiment_results/vit_base_config.json'))
                config.num_labels = 4
                config._attn_implementation = 'eager'
                reference = ViTForImageClassification(config)
            reference.load_state_dict(checkpoint['state_dict'], strict=True)
            for sample in samples:
                expected = context['predict_single_image'](sample, reference, model_id).set_index('Kelas')['Probabilitas']
                response = client.post('/api/v1/predict', data={'model': model_id}, files={'image': (sample.name, sample.read_bytes(), 'image/jpeg')})
                assert response.status_code == 200, response.text
                actual = response.json()
                difference = max(abs(row['score'] - float(expected[row['class']])) for row in actual['scores'])
                assert actual['predicted_class'] == expected.idxmax()
                # Same CPU, precision and source transform: check exact equality, then record the observed difference.
                assert difference == 0.0, difference
                records.append(dict(sample=sample.name, image_sha256=hashlib.sha256(sample.read_bytes()).hexdigest(),
                                    model=model_id, notebook_top_class=expected.idxmax(), max_abs_score_difference=difference,
                                    status='PASS', api_response=actual))
            del reference, checkpoint
        invalid = client.post('/api/v1/predict', data={'model': 'vit'}, files={'image': ('invalid.txt', b'invalid test input', 'text/plain')})
        assert invalid.status_code == 415
        report = dict(
            tested_at=datetime.now(ZoneInfo('Asia/Jakarta')).isoformat(),
            device='cpu', precision='float32', attention='eager', python=platform.python_version(),
            torch=torch.__version__, transformers=transformers.__version__,
            method='Notebook AST: original ConvBlock, CustomCNN, eval_transform, model_logits, predict_single_image; official ViT base config; same full checkpoints. No training or full notebook rerun.',
            measured_max_abs_score_difference=max(row['max_abs_score_difference'] for row in records),
            limitation='Measured on two supplied images and this CPU environment only; GPU and other devices may differ.',
            checkpoint_sha256=client.get('/api/v1/models').json(), results=records,
            invalid_file=dict(status='PASS', http_status=invalid.status_code, response=invalid.json()),
        )
    output = ROOT / 'evidence/test_results/notebook_consistency.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(f'{len(records)} real inferences match notebook; max score difference={report["measured_max_abs_score_difference"]}; invalid=415')
    print(output)


if __name__ == '__main__':
    main()
