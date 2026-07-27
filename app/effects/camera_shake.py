"""Camera shake effect implementation."""

import numpy as np
import cv2
from app.utils.types import Frame


class CameraShakeEffect:
    """Apply camera shake effect."""

    def __init__(self, intensity: int = 5, seed: int = 42) -> None:
        """Initialize camera shake effect.

        Args:
            intensity: Shake intensity in pixels
            seed: Random seed for reproducibility
        """
        self.intensity = intensity
        np.random.seed(seed)

    def apply(self, frame: Frame, frame_index: int) -> Frame:
        """Apply camera shake effect.

        Args:
            frame: Input frame
            frame_index: Frame index for seeding

        Returns:
            Frame with camera shake
        """
        h, w = frame.shape[:2]

        # Generate random offsets
        np.random.seed(frame_index)
        dx = np.random.randint(-self.intensity, self.intensity)
        dy = np.random.randint(-self.intensity, self.intensity)

        # Create affine transformation
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        shaken = cv2.warpAffine(frame, M, (w, h))

        return shaken
