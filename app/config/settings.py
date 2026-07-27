"""Application settings management."""

from pathlib import Path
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
    device: str = "cpu"  # Default to CPU for compatibility

    # UI Settings
    theme: str = "dark"
    language: str = "en"

    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "ignore"

    def model_post_init(self, __context) -> None:
        """Create necessary directories after model initialization."""
        for directory in [self.models_dir, self.output_dir, self.cache_dir, self.assets_dir]:
            directory.mkdir(parents=True, exist_ok=True)


# Global settings instance
try:
    settings = Settings()
except Exception as e:
    print(f"Warning: Could not load settings: {e}")
    settings = Settings(_env_file=None)
