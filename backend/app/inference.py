import time
from threading import Lock

import torch
from PIL import Image
from pydantic import BaseModel, Field

from .ml import CLASS_NAMES, DISPLAY_LABELS, ModelRegistry


class ClassScore(BaseModel):
    class_name: str = Field(serialization_alias='class')
    label: str
    score: float


class Prediction(BaseModel):
    model: str
    predicted_class: str
    display_label: str
    scores: list[ClassScore]
    inference_ms: float


class InferenceService:
    def __init__(self, registry: ModelRegistry):
        self.registry = registry
        self.lock = Lock()

    def predict(self, image: Image.Image, model_id: str) -> Prediction:
        with self.lock, torch.inference_mode():
            loaded = self.registry.models[model_id]
            started = time.perf_counter()
            tensor = loaded.transform(image).unsqueeze(0).to(self.registry.device)
            if self.registry.device.type == 'cuda':
                with torch.autocast(device_type='cuda', dtype=torch.float16):
                    logits = loaded.network(pixel_values=tensor).logits if model_id == 'vit' else loaded.network(tensor)
            else:
                logits = loaded.network(pixel_values=tensor).logits if model_id == 'vit' else loaded.network(tensor)
            scores = torch.softmax(logits.float(), dim=1).squeeze(0).cpu()
            if scores.shape != (4,) or not torch.isfinite(scores).all():
                raise RuntimeError('Model menghasilkan skor tidak valid.')
            winner = int(scores.argmax())
            return Prediction(
                model=model_id, predicted_class=loaded.metadata['class_names'][winner],
                display_label=DISPLAY_LABELS[winner],
                scores=[ClassScore(class_name=name, label=label, score=float(score))
                        for name, label, score in zip(CLASS_NAMES, DISPLAY_LABELS, scores)],
                inference_ms=round((time.perf_counter() - started) * 1000, 3),
            )
