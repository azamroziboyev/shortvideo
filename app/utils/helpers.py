"""Helper functions."""

from typing import Tuple, Optional
import numpy as np
from app.utils.types import BBox, Coordinate


def clip_value(value: float, min_val: float, max_val: float) -> float:
    """Clip value between min and max."""
    return max(min_val, min(max_val, value))


def linear_interpolation(start: float, end: float, t: float) -> float:
    """Linear interpolation between two values.

    Args:
        start: Start value
        end: End value
        t: Time parameter (0 to 1)

    Returns:
        Interpolated value
    """
    return start + (end - start) * t


def easing_in_out_cubic(t: float) -> float:
    """Cubic easing in-out function.

    Args:
        t: Time parameter (0 to 1)

    Returns:
        Eased value
    """
    if t < 0.5:
        return 4 * t * t * t
    else:
        return 1 - pow(-2 * t + 2, 3) / 2


def smooth_center(current: Coordinate, target: Coordinate, smoothness: float) -> Coordinate:
    """Smoothly interpolate center position.

    Args:
        current: Current center
        target: Target center
        smoothness: Smoothness factor (0-1)

    Returns:
        Smoothed center
    """
    x = int(current[0] + (target[0] - current[0]) * smoothness)
    y = int(current[1] + (target[1] - current[1]) * smoothness)
    return (x, y)


def calculate_iou(box1: BBox, box2: BBox) -> float:
    """Calculate Intersection over Union (IoU) between two boxes.

    Args:
        box1: First bounding box (x1, y1, x2, y2)
        box2: Second bounding box (x1, y1, x2, y2)

    Returns:
        IoU value (0-1)
    """
    x1_min, y1_min, x1_max, y1_max = box1
    x2_min, y2_min, x2_max, y2_max = box2

    # Calculate intersection
    x_min = max(x1_min, x2_min)
    y_min = max(y1_min, y2_min)
    x_max = min(x1_max, x2_max)
    y_max = min(y1_max, y2_max)

    if x_max < x_min or y_max < y_min:
        return 0.0

    intersection = (x_max - x_min) * (y_max - y_min)

    # Calculate union
    box1_area = (x1_max - x1_min) * (y1_max - y1_min)
    box2_area = (x2_max - x2_min) * (y2_max - y2_min)
    union = box1_area + box2_area - intersection

    return intersection / union if union > 0 else 0.0
