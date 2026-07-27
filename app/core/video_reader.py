"""Video reading functionality."""

from pathlib import Path
from typing import Optional, Iterator
import cv2
import numpy as np
from app.utils.logger import get_logger
from app.utils.types import Frame, VideoMetadata

logger = get_logger(__name__)


class VideoReader:
    """Read video files frame by frame."""

    def __init__(self, video_path: Path | str) -> None:
        """Initialize video reader.

        Args:
            video_path: Path to video file
        """
        self.video_path = Path(video_path)
        self.cap = cv2.VideoCapture(str(self.video_path))

        if not self.cap.isOpened():
            raise RuntimeError(f"Failed to open video: {self.video_path}")

        self.metadata = self._extract_metadata()
        logger.info(f"Video loaded: {self.video_path}")
        logger.info(f"Resolution: {self.metadata.width}x{self.metadata.height}")
        logger.info(f"FPS: {self.metadata.fps}")
        logger.info(f"Total frames: {self.metadata.total_frames}")

    def _extract_metadata(self) -> VideoMetadata:
        """Extract video metadata.

        Returns:
            VideoMetadata instance
        """
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = self.cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration_seconds = total_frames / fps if fps > 0 else 0
        codec = int(self.cap.get(cv2.CAP_PROP_FOURCC))
        codec_str = "".join([chr((codec >> (8 * i)) & 0xFF) for i in range(4)])

        return VideoMetadata(
            width=width,
            height=height,
            fps=fps,
            total_frames=total_frames,
            duration_seconds=duration_seconds,
            codec=codec_str,
        )

    def read_frame(self) -> tuple[bool, Optional[Frame]]:
        """Read next frame.

        Returns:
            Tuple of (success, frame)
        """
        ret, frame = self.cap.read()
        return ret, frame if ret else None

    def get_frame_at(self, frame_index: int) -> Optional[Frame]:
        """Get frame at specific index.

        Args:
            frame_index: Frame index

        Returns:
            Frame or None if invalid
        """
        if frame_index < 0 or frame_index >= self.metadata.total_frames:
            return None

        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
        ret, frame = self.cap.read()
        return frame if ret else None

    def iterate_frames(self, start: int = 0, end: Optional[int] = None) -> Iterator[Frame]:
        """Iterate through frames.

        Args:
            start: Start frame index
            end: End frame index (exclusive)

        Yields:
            Frame at each index
        """
        if end is None:
            end = self.metadata.total_frames

        for frame_idx in range(start, end):
            frame = self.get_frame_at(frame_idx)
            if frame is not None:
                yield frame
            else:
                break

    def reset(self) -> None:
        """Reset to first frame."""
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    def close(self) -> None:
        """Close video file."""
        if self.cap:
            self.cap.release()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()

    def __del__(self):
        """Cleanup."""
        self.close()
