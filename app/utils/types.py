"""Type definitions and dataclasses."""

from dataclasses import dataclass
from typing import Tuple, List, Optional, Dict, Any
import numpy as np

# Type aliases
Frame = np.ndarray  # BGR frame (H, W, 3)
Coordinate = Tuple[int, int]  # (x, y)
BBox = Tuple[int, int, int, int]  # (x1, y1, x2, y2)
TrackID = int


@dataclass
class Detection:
    """Object detection result."""

    track_id: Optional[int]
    class_id: int
    class_name: str
    confidence: float
    bbox: BBox  # (x1, y1, x2, y2)
    center: Coordinate

    def get_width(self) -> int:
        """Get bbox width."""
        return self.bbox[2] - self.bbox[0]

    def get_height(self) -> int:
        """Get bbox height."""
        return self.bbox[3] - self.bbox[1]


@dataclass
class VideoMetadata:
    """Video metadata."""

    width: int
    height: int
    fps: float
    total_frames: int
    duration_seconds: float
    codec: str


@dataclass
class TrackingState:
    """Player tracking state."""

    player_id: Optional[int]
    current_center: Optional[Coordinate]
    smoothed_center: Optional[Coordinate]
    bbox: Optional[BBox]
    confidence: float
    frame_index: int


@dataclass
class EffectConfig:
    """Effect configuration."""

    enabled: bool = True
    intensity: float = 1.0
    start_frame: int = 0
    end_frame: Optional[int] = None
    params: Dict[str, Any] = None

    def __post_init__(self) -> None:
        if self.params is None:
            self.params = {}
