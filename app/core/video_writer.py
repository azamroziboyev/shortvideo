"""Video writing functionality."""

from pathlib import Path
from typing import Optional
import cv2
import numpy as np
from app.utils.logger import get_logger
from app.utils.types import Frame, VideoMetadata

logger = get_logger(__name__)


class VideoWriter:
    """Write video files."""

    def __init__(
        self,
        output_path: Path | str,
        width: int,
        height: int,
        fps: float,
        fourcc: str = "mp4v",
    ) -> None:
        """Initialize video writer.

        Args:
            output_path: Output video file path
            width: Video width
            height: Video height
            fps: Frames per second
            fourcc: Video codec FourCC code
        """
        self.output_path = Path(output_path)
        self.width = width
        self.height = height
        self.fps = fps

        # Create output directory
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        # Convert fourcc string to code
        fourcc_code = cv2.VideoWriter_fourcc(*fourcc)

        self.writer = cv2.VideoWriter(
            str(self.output_path),
            fourcc_code,
            fps,
            (width, height),
        )

        if not self.writer.isOpened():
            raise RuntimeError(f"Failed to initialize VideoWriter for {self.output_path}")

        logger.info(
            f"VideoWriter initialized: {width}x{height} @ {fps} FPS -> {self.output_path}"
        )

    def write_frame(self, frame: Frame) -> None:
        """Write frame to video.

        Args:
            frame: Frame to write
        """
        if frame.shape[1] != self.width or frame.shape[0] != self.height:
            frame = cv2.resize(frame, (self.width, self.height))

        self.writer.write(frame)

    def close(self) -> None:
        """Close video writer."""
        if self.writer:
            self.writer.release()
            logger.info(f"Video saved: {self.output_path}")

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()

    def __del__(self):
        """Cleanup."""
        self.close()
