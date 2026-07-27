"""Zoom effect implementation."""

from typing import Optional, Tuple
import numpy as np
import cv2
from app.utils.types import Frame
from app.utils.helpers import easing_in_out_cubic, linear_interpolation


class ZoomEffect:
    """Smooth zoom in/out effect."""

    def __init__(self, duration_frames: int = 30, target_zoom: float = 1.5) -> None:
        """Initialize zoom effect.

        Args:
            duration_frames: Duration of zoom effect
            target_zoom: Target zoom factor
        """
        self.duration_frames = duration_frames
        self.target_zoom = target_zoom
        self.start_frame: Optional[int] = None

    def apply(self, frame: Frame, current_frame: int, center: Tuple[int, int]) -> Frame:
        """Apply zoom effect.

        Args:
            frame: Input frame
            current_frame: Current frame index
            center: Center point for zoom

        Returns:
            Zoomed frame
        """
        if self.start_frame is None:
            self.start_frame = current_frame

        elapsed = current_frame - self.start_frame
        if elapsed < 0 or elapsed > self.duration_frames:
            return frame

        # Calculate eased progress
        progress = elapsed / self.duration_frames
        eased_progress = easing_in_out_cubic(progress)

        # Interpolate zoom factor
        zoom_factor = linear_interpolation(1.0, self.target_zoom, eased_progress)

        # Apply zoom
        h, w = frame.shape[:2]
        new_w = int(w / zoom_factor)
        new_h = int(h / zoom_factor)

        x_offset = max(0, center[0] - new_w // 2)
        y_offset = max(0, center[1] - new_h // 2)

        x_offset = min(x_offset, w - new_w)
        y_offset = min(y_offset, h - new_h)

        cropped = frame[y_offset : y_offset + new_h, x_offset : x_offset + new_w]
        return cv2.resize(cropped, (w, h), interpolation=cv2.INTER_LANCZOS4)
