import io
import warnings
from pathlib import Path

from fastapi import HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError

from .config import Settings

FORMATS = {'.jpg': ('image/jpeg', 'JPEG'), '.jpeg': ('image/jpeg', 'JPEG'), '.png': ('image/png', 'PNG')}


async def read_image(upload: UploadFile, settings: Settings) -> Image.Image:
    try:
        expected = FORMATS.get(Path(upload.filename or '').suffix.lower())
        if expected is None or upload.content_type != expected[0]:
            raise HTTPException(415, 'Gunakan gambar JPG, JPEG, atau PNG dengan tipe file yang sesuai.')
        data = await upload.read(settings.upload_bytes + 1)
        if len(data) > settings.upload_bytes:
            raise HTTPException(413, f'Ukuran gambar maksimal {settings.max_upload_mb} MB.')
        if not data:
            raise HTTPException(400, 'File gambar kosong.')
        try:
            with warnings.catch_warnings():
                warnings.simplefilter('error', Image.DecompressionBombWarning)
                with Image.open(io.BytesIO(data)) as image:
                    if image.format != expected[1]:
                        raise HTTPException(415, 'Isi gambar tidak sesuai ekstensi file.')
                    if image.width * image.height > settings.max_image_pixels:
                        raise HTTPException(400, 'Resolusi gambar terlalu besar untuk prototipe ini.')
                    image.verify()
                with Image.open(io.BytesIO(data)) as image:
                    image.load()
                    return image.convert('RGB')
        except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError, Image.DecompressionBombWarning):
            raise HTTPException(400, 'Gambar tidak dapat dibaca atau rusak.') from None
    finally:
        await upload.close()
