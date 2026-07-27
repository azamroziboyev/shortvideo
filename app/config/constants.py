"""Application constants."""

from enum import Enum

# Video Settings
SHORTS_WIDTH = 1080
SHORTS_HEIGHT = 1920
SHORTS_ASPECT_RATIO = 9 / 16

# Quality Presets
class QualityPreset(Enum):
    """Video quality presets."""
    HIGH = {"bitrate": "5000k", "label": "High (5 Mbps)"}
    ULTRA = {"bitrate": "8000k", "label": "Ultra (8 Mbps)"}
    MAXIMUM = {"bitrate": "12000k", "label": "Maximum (12 Mbps)"}

# FPS Options
FPS_OPTIONS = [30, 60]

# Codec
VIDEO_CODEC = "h264"
AUDIO_CODEC = "aac"

# Default Paths
MODELS_DIR = "models"
OUTPUT_DIR = "output"
CACHE_DIR = "cache"

# YOLO Models
YOLO_MODEL = "yolov8m.pt"  # Medium model for balance
CONFIDENCE_THRESHOLD = 0.5
IOU_THRESHOLD = 0.45

# Tracking
MAX_AGE = 30  # Maximum frames to keep tracking after detection
MIN_HITS = 3  # Minimum detections before tracking starts

# Effects Defaults
ZOOM_SPEED = 0.1  # Smooth zoom factor
CAMERA_SHAKE_INTENSITY = 5  # Pixels
MOTION_BLUR_AMOUNT = 15  # Kernel size
FLASH_DURATION = 0.3  # Seconds
FREEZE_FRAME_DURATION = 0.5  # Seconds

# Player Tracking
TRACKING_SMOOTHNESS = 0.7  # 0-1, higher = smoother
CENTER_PADDING = 0.3  # Keep player within 30% from center
