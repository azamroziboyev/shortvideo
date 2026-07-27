"""Frame processing utilities."""

from typing import Tuple
import cv2
import numpy as np
from app.utils.types import Frame, BBox
from app.config.constants import SHORTS_WIDTH, SHORTS_HEIGHT, SHORTS_ASPECT_RATIO


class FrameProcessor:
    """Process and transform frames."""

    @staticmethod
    def resize_to_shorts(frame: Frame) -> Frame:
        """Resize frame to YouTube Shorts format (1080x1920).

        Args:
            frame: Input frame

        Returns:
            Resized frame
        """
        return cv2.resize(frame, (SHORTS_WIDTH, SHORTS_HEIGHT), interpolation=cv2.INTER_LANCZOS4)

    @staticmethod
    def crop_to_shorts(frame: Frame) -> Frame:
        """Crop frame to YouTube Shorts aspect ratio.

        Centers the crop on the frame.

        Args:
            frame: Input frame

        Returns:
            Cropped frame
        """
        h, w = frame.shape[:2]
        current_aspect = w / h

        if current_aspect > SHORTS_ASPECT_RATIO:
            # Too wide, crop width
            new_w = int(h * SHORTS_ASPECT_RATIO)
            x_offset = (w - new_w) // 2
            return frame[:, x_offset : x_offset + new_w]
        else:
            # Too tall, crop height
            new_h = int(w / SHORTS_ASPECT_RATIO)
            y_offset = (h - new_h) // 2
            return frame[y_offset : y_offset + new_h, :]

    @staticmethod
    def zoom_frame(frame: Frame, zoom_factor: float, center: Tuple[int, int]) -> Frame:
        """Apply zoom to frame.

        Args:
            frame: Input frame
            zoom_factor: Zoom factor (>1 to zoom in)
            center: Center point of zoom (x, y)

        Returns:
            Zoomed frame
        """
        h, w = frame.shape[:2]
        new_w = int(w / zoom_factor)
        new_h = int(h / zoom_factor)

        x_offset = max(0, center[0] - new_w // 2)
        y_offset = max(0, center[1] - new_h // 2)

        x_offset = min(x_offset, w - new_w)
        y_offset = min(y_offset, h - new_h)

        cropped = frame[y_offset : y_offset + new_h, x_offset : x_offset + new_w]
        return cv2.resize(cropped, (w, h), interpolation=cv2.INTER_LANCZOS4)

    @staticmethod
    def draw_bbox(frame: Frame, bbox: BBox, color: Tuple[int, int, int] = (0, 255, 0), thickness: int = 2) -> Frame:
        """Draw bounding box on frame.

        Args:
            frame: Input frame
            bbox: Bounding box (x1, y1, x2, y2)
            color: Color in BGR format
            thickness: Line thickness

        Returns:
            Frame with drawn bbox
        """
        frame_copy = frame.copy()
        x1, y1, x2, y2 = bbox
        cv2.rectangle(frame_copy, (x1, y1), (x2, y2), color, thickness)
        return frame_copy

    @staticmethod
    def normalize_frame(frame: Frame) -> np.ndarray:
        """Normalize frame to [0, 1].

        Args:
            frame: Input frame

        Returns:
            Normalized frame
        """
        return frame.astype(np.float32) / 255.0

    @staticmethod
    def denormalize_frame(frame: np.ndarray) -> Frame:
        """Denormalize frame from [0, 1] to [0, 255].

        Args:
            frame: Normalized frame

        Returns:
            Denormalized frame
        """
        return (np.clip(frame, 0, 1) * 255).astype(np.uint8)
