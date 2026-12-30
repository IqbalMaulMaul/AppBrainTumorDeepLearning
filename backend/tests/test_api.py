from pathlib import Path
from io import BytesIO

import pytest
import torch
from fastapi.testclient import TestClient
from PIL import Image

from app.config import Settings
from app.main import create_app
from app.ml import CLASS_NAMES, validate_checkpoint

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope='module')
def client():
    with TestClient(create_app(Settings(device='cpu'))) as instance:
        assert instance.get('/api/v1/health').json()['status'] == 'ok', 'Kedua checkpoint asli diperlukan.'
        yield instance


def test_readiness_without_checkpoints(tmp_path):
    with TestClient(create_app(Settings(model_dir=tmp_path))) as instance:
        health = instance.get('/api/v1/health').json()
        assert health['status'] == 'degraded'
        assert not any(model['loaded'] for model in health['models'].values())
        with (ROOT / 'assets/demo_images/sample_glioma.jpg').open('rb') as image:
            response = instance.post('/api/v1/predict', data={'model': 'vit'}, files={'image': ('mri.jpg', image, 'image/jpeg')})
        assert response.status_code == 503


def test_metadata(client):
    data = client.get('/api/v1/models').json()['models']
    assert all(model['loaded'] and model['class_names'] == CLASS_NAMES for model in data)
    assert all(len(model['checkpoint_sha256']) == 64 for model in data)
    assert 'C:\\' not in str(data)


@pytest.mark.parametrize('sample', ['sample_glioma.jpg', 'sample_pituitary.jpg'])
def test_real_compare(client, sample):
    with (ROOT / 'assets/demo_images' / sample).open('rb') as image:
        response = client.post('/api/v1/compare', files={'image': (sample, image, 'image/jpeg')})
    assert response.status_code == 200, response.text
    for model, result in response.json().items():
        assert result['model'] == model
        assert [score['class'] for score in result['scores']] == CLASS_NAMES
        assert sum(score['score'] for score in result['scores']) == pytest.approx(1, abs=1e-6)
        assert result['predicted_class'] == max(result['scores'], key=lambda score: score['score'])['class']
        assert result['inference_ms'] > 0


@pytest.mark.parametrize('model', ['cnn', 'vit'])
def test_real_predict(client, model):
    image = (ROOT / 'assets/demo_images/sample_glioma.jpg').read_bytes()
    response = client.post('/api/v1/predict', data={'model': model}, files={'image': ('mri.jpg', image, 'image/jpeg')})
    assert response.status_code == 200
    assert response.json()['model'] == model


@pytest.mark.parametrize('filename,data,mime,expected', [
    ('invalid.txt', b'not an image', 'text/plain', 415),
    ('corrupt.jpg', b'not an image', 'image/jpeg', 400),
    ('empty.png', b'', 'image/png', 400),
    ('large.jpg', b'x' * (10 * 1024 * 1024 + 1), 'image/jpeg', 413),
    ('wrong.jpg', b'not an image', 'image/png', 415),
], ids=['text', 'corrupt', 'empty', 'oversized', 'mime-mismatch'])
def test_invalid_upload(client, filename, data, mime, expected):
    response = client.post('/api/v1/predict', data={'model': 'vit'}, files={'image': (filename, data, mime)})
    assert response.status_code == expected
    assert response.json()['detail']


def test_unknown_model(client):
    response = client.post('/api/v1/predict', data={'model': 'unknown'}, files={'image': ('a.jpg', b'x', 'image/jpeg')})
    assert response.status_code == 422


def test_missing_upload(client):
    assert client.post('/api/v1/compare').status_code == 422


def test_checkpoint_validation():
    with pytest.raises(ValueError):
        validate_checkpoint({}, 'cnn')


@pytest.mark.parametrize('mode', ['L', 'RGBA'])
def test_grayscale_and_alpha_images(client, mode):
    with Image.open(ROOT / 'assets/demo_images/sample_glioma.jpg') as source:
        buffer = BytesIO()
        source.convert(mode).save(buffer, format='PNG')
    response = client.post('/api/v1/predict', data={'model': 'cnn'}, files={'image': ('mri.png', buffer.getvalue(), 'image/png')})
    assert response.status_code == 200
    assert len(response.json()['scores']) == 4


def test_decoder_format_matches_extension(client):
    data = (ROOT / 'assets/demo_images/sample_glioma.jpg').read_bytes()
    response = client.post('/api/v1/compare', files={'image': ('wrong.png', data, 'image/png')})
    assert response.status_code == 415


def test_cors(client):
    allowed = client.options('/api/v1/compare', headers={'Origin': 'http://127.0.0.1:5173', 'Access-Control-Request-Method': 'POST'})
    assert allowed.headers['access-control-allow-origin'] == 'http://127.0.0.1:5173'
    rejected = client.options('/api/v1/compare', headers={'Origin': 'https://unrelated.example', 'Access-Control-Request-Method': 'POST'})
    assert 'access-control-allow-origin' not in rejected.headers


def test_reject_incompatible_metadata():
    checkpoint = torch.load(ROOT / 'backend/models/custom_cnn_brain_mri.pth', map_location='cpu', weights_only=True)
    for key, value in [('class_names', list(reversed(CLASS_NAMES))), ('label2id', {}), ('image_std', [0, 0, 0]), ('image_mean', [float('nan')] * 3), ('image_size', 256), ('model_name', 'other')]:
        with pytest.raises(ValueError):
            validate_checkpoint({**checkpoint, key: value}, 'cnn')


def test_request_body_limit(client):
    response = client.post('/api/v1/compare', content=b'x' * (11 * 1024 * 1024), headers={'Content-Type': 'application/octet-stream'})
    assert response.status_code == 413
