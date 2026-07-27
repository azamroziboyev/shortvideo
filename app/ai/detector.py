"""YOLO object detection."""

from typing import List, Optional
import numpy as np
from ultralytics import YOLO
from app.utils.logger import get_logger
from app.utils.types import Frame, Detection, BBox
from app.config.constants import YOLO_MODEL, CONFIDENCE_THRESHOLD, IOU_THRESHOLD

logger = get_logger(__name__)


class Detector:
    """YOLO-based object detector."""

    # COCO class indices
    PERSON_CLASS = 0
    SPORTS_BALL_CLASS = 32

    def __init__(self, model_name: str = YOLO_MODEL, device: str = "cuda") -> None:
        """Initialize detector.

        Args:
            model_name: YOLO model name
            device: Device to run on ('cuda' or 'cpu')
        """
        try:
            self.model = YOLO(model_name)
            self.model.to(device)
            self.device = device
            logger.info(f"Detector initialized with {model_name} on {device}")
        except Exception as e:
            logger.error(f"Failed to initialize detector: {e}")
            raise

    def detect(self, frame: Frame, conf: float = CONFIDENCE_THRESHOLD) -> List[Detection]:
        """Detect objects in frame.

        Args:
            frame: Input frame
            conf: Confidence threshold

        Returns:
            List of detections
        """
        results = self.model(frame, conf=conf, iou=IOU_THRESHOLD, verbose=False)
        detections = []

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])
                class_name = result.names[class_id]

                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2

                detection = Detection(
                    track_id=None,
                    class_id=class_id,
                    class_name=class_name,
                    confidence=confidence,
                    bbox=(x1, y1, x2, y2),
                    center=(center_x, center_y),
                )
                detections.append(detection)

        return detections

    def detect_players(self, frame: Frame) -> List[Detection]:
        """Detect players (persons) in frame.

        Args:
            frame: Input frame

        Returns:
            List of player detections
        """
        detections = self.detect(frame)
        return [d for d in detections if d.class_id == self.PERSON_CLASS]

    def detect_ball(self, frame: Frame) -> Optional[Detection]:
        """Detect football (sports ball) in frame.

        Args:
            frame: Input frame

        Returns:
            Ball detection or None
        """
        detections = self.detect(frame)
        for d in detections:
            if d.class_id == self.SPORTS_BALL_CLASS:
                return d
        return None
