from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BACKEND_DIR / '.env', extra='ignore')

    model_dir: Path = BACKEND_DIR / 'models'
    device: Literal['auto', 'cpu', 'cuda'] = 'auto'
    max_upload_mb: int = Field(default=10, ge=1, le=50)
    max_image_pixels: int = Field(default=16_000_000, ge=1)
    cors_origins: str = 'http://127.0.0.1:5173,http://localhost:5173'
    torch_threads: int = Field(default=4, ge=1)

    @property
    def checkpoint_dir(self) -> Path:
        return self.model_dir if self.model_dir.is_absolute() else BACKEND_DIR / self.model_dir

    @property
    def upload_bytes(self) -> int:
        return self.max_upload_mb * 1024 * 1024
