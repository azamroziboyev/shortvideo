"""Video export quality presets."""

from dataclasses import dataclass
from typing import Literal


@dataclass
class QualityPreset:
    """Video quality preset."""

    name: str
    bitrate: str  # e.g., "5000k"
    fps: int
    codec: str  # "h264" or "h265"

    @classmethod
    def high_30fps(cls) -> "QualityPreset":
        """High quality, 30 FPS."""
        return cls(name="High (30 FPS)", bitrate="5000k", fps=30, codec="h264")

    @classmethod
    def high_60fps(cls) -> "QualityPreset":
        """High quality, 60 FPS."""
        return cls(name="High (60 FPS)", bitrate="8000k", fps=60, codec="h264")

    @classmethod
    def ultra_30fps(cls) -> "QualityPreset":
        """Ultra quality, 30 FPS."""
        return cls(name="Ultra (30 FPS)", bitrate="8000k", fps=30, codec="h264")

    @classmethod
    def ultra_60fps(cls) -> "QualityPreset":
        """Ultra quality, 60 FPS."""
        return cls(name="Ultra (60 FPS)", bitrate="12000k", fps=60, codec="h264")

    @classmethod
    def maximum_60fps(cls) -> "QualityPreset":
        """Maximum quality, 60 FPS."""
        return cls(name="Maximum (60 FPS)", bitrate="16000k", fps=60, codec="h264")
