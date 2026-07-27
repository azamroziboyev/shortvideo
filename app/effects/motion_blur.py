"""Motion blur effect implementation."""

import cv2
import numpy as np
from app.utils.types import Frame


class MotionBlurEffect:
    """Apply motion blur effect."""

    def __init__(self, kernel_size: int = 15, angle: float = 0) -> None:
        """Initialize motion blur effect.

        Args:
            kernel_size: Size of motion blur kernel (odd number)
            angle: Angle of motion blur in degrees
        """
        if kernel_size % 2 == 0:
            kernel_size += 1
        self.kernel_size = kernel_size
        self.angle = angle

    def apply(self, frame: Frame) -> Frame:
        """Apply motion blur effect.

        Args:
            frame: Input frame

        Returns:
            Frame with motion blur
        """
        # Create motion blur kernel
        kernel = cv2.getRotationMatrix2D(
            (self.kernel_size // 2, self.kernel_size // 2),
            self.angle,
            1.0,
        )

        kernel_matrix = np.zeros((self.kernel_size, self.kernel_size))
        cv2.line(kernel_matrix, (0, self.kernel_size // 2), (self.kernel_size - 1, self.kernel_size // 2), 1, 1)
        kernel_matrix = kernel_matrix / self.kernel_size

        # Apply filter
        return cv2.filter2D(frame, -1, kernel_matrix)
