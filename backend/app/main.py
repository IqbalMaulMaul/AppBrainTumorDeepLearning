import logging
from contextlib import asynccontextmanager
from typing import Annotated, Literal

import anyio
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from .config import Settings
from .images import read_image
from .inference import InferenceService, Prediction
from .ml import CLASS_NAMES, MODEL_FILES, MODEL_NAMES, ModelRegistry
from .upload_limit import UploadLimitMiddleware

LOGGER = logging.getLogger(__name__)


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    registry = ModelRegistry(settings)
    service = InferenceService(registry)

    @asynccontextmanager
    async def lifespan(app):
        await anyio.to_thread.run_sync(registry.load)
        app.state.inference_limiter = anyio.CapacityLimiter(1)
        yield
        registry.models.clear()

    app = FastAPI(title='BrainTumor AI — Local Inference API', version='1.0.0', lifespan=lifespan)
    app.state.registry = registry
    app.state.settings = settings
    app.add_middleware(UploadLimitMiddleware, limit=settings.upload_bytes + 64 * 1024)
    app.add_middleware(
        CORSMiddleware, allow_origins=settings.cors_origins.split(','),
        allow_methods=['GET', 'POST'], allow_headers=['Content-Type'],
    )

    @app.get('/api/v1/health')
    def health():
        return {
            'status': 'ok' if len(registry.models) == 2 else 'degraded',
            'models': registry.status(), 'device': registry.device.type,
            'max_upload_mb': settings.max_upload_mb,
        }

    @app.get('/api/v1/models')
    def models():
        return {'models': [
            {
                'id': model_id, 'name': MODEL_NAMES[model_id], 'primary': model_id == 'vit',
                **registry.status()[model_id],
                'class_names': registry.models[model_id].metadata['class_names'] if model_id in registry.models else CLASS_NAMES,
                'image_size': registry.models[model_id].metadata['image_size'] if model_id in registry.models else None,
                'checkpoint_sha256': registry.models[model_id].sha256 if model_id in registry.models else None,
            } for model_id in MODEL_FILES
        ]}

    async def run(image: UploadFile, model_ids: list[str]):
        decoded = await read_image(image, settings)
        try:
            if any(model_id not in registry.models for model_id in model_ids):
                raise HTTPException(503, 'Model belum siap. Periksa checkpoint dan log backend.')
            def compute():
                return {model_id: service.predict(decoded, model_id) for model_id in model_ids}
            try:
                return await anyio.to_thread.run_sync(compute, limiter=app.state.inference_limiter)
            except Exception:
                LOGGER.exception('Inferensi gagal untuk %s', model_ids)
                raise HTTPException(500, 'Inferensi gagal. Periksa log backend lalu coba lagi.') from None
        finally:
            decoded.close()

    @app.post('/api/v1/predict', response_model=Prediction)
    async def predict(image: Annotated[UploadFile, File()], model: Annotated[Literal['vit', 'cnn'], Form()]):
        return (await run(image, [model]))[model]

    @app.post('/api/v1/compare', response_model=dict[str, Prediction])
    async def compare(image: Annotated[UploadFile, File()]):
        return await run(image, ['vit', 'cnn'])

    return app


app = create_app()
