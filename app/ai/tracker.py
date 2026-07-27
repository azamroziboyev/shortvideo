"""Object tracking using ByteTrack."""

from typing import List, Optional
import numpy as np
from bytetrack import BYTETracker
from app.utils.logger import get_logger
from app.utils.types import Detection, Frame, TrackingState
from app.config.constants import MAX_AGE, MIN_HITS

logger = get_logger(__name__)


class Tracker:
    """ByteTrack-based multi-object tracker."""

    def __init__(self, track_thresh: float = 0.5, track_buffer: int = 30, match_thresh: float = 0.8) -> None:
        """Initialize tracker.

        Args:
            track_thresh: Tracking confidence threshold
            track_buffer: Buffer size for tracking
            match_thresh: Matching threshold
        """
        self.tracker = BYTETracker(track_thresh, track_buffer, match_thresh)
        self.player_track_id: Optional[int] = None
        self.tracking_state: Optional[TrackingState] = None

    def update(self, detections: List[Detection]) -> List[Detection]:
        """Update tracker with new detections.

        Args:
            detections: List of detections

        Returns:
            Updated detections with track IDs
        """
        if not detections:
            return []

        # Convert detections to format expected by ByteTrack
        dets = np.array(
            [
                [d.bbox[0], d.bbox[1], d.bbox[2], d.bbox[3], d.confidence]
                for d in detections
            ]
        )

        # Update tracker
        tracks = self.tracker.update(dets, img_info=(0, 0), img_size=(0, 0))

        # Assign track IDs
        tracked_detections = []
        for i, det in enumerate(detections):
            if i < len(tracks):
                track = tracks[i]
                det.track_id = int(track.track_id)
            tracked_detections.append(det)

        return tracked_detections

    def set_tracked_player(self, player_id: int) -> None:
        """Set player to track.

        Args:
            player_id: Player track ID
        """
        self.player_track_id = player_id
        logger.info(f"Tracking player {player_id}")

    def get_tracked_player(self, detections: List[Detection]) -> Optional[Detection]:
        """Get tracked player detection.

        Args:
            detections: List of detections

        Returns:
            Tracked player detection or None
        """
        if self.player_track_id is None:
            return None

        for det in detections:
            if det.track_id == self.player_track_id:
                return det

        return None
