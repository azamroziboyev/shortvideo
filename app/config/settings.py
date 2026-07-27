"""Application settings management."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings."""

    # Paths
    models_dir: Path = Field(default=Path("models"))
    output_dir: Path = Field(default=Path("output"))
    cache_dir: Path = Field(default=Path("cache"))
    assets_dir: Path = Field(default=Path("app/assets"))

    # Video Settings
    shorts_width: int = 1080
    shorts_height: int = 1920
    default_fps: int = 30

    # AI Settings
    yolo_model: str = "yolov8m.pt"
    confidence_threshold: float = 0.5
    device: str = "cuda"  # or "cpu"

    # UI Settings
    theme: str = "dark"
    language: str = "en"

    class Config:
        env_file = ".env"
        case_sensitive = False

    def __post_init__(self) -> None:
        """Create necessary directories."""
        for directory in [self.models_dir, self.output_dir, self.cache_dir, self.assets_dir]:
            directory.mkdir(parents=True, exist_ok=True)


# Global settings instance
settings = Settings()
