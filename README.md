# AI Football Shorts Editor

A professional desktop application that automatically converts football match highlight videos into engaging YouTube Shorts (9:16) with AI-powered editing.

## Features

- 🎥 Automatic video conversion (landscape to 9:16 Shorts format)
- 🤖 AI player detection and tracking (YOLO)
- ⚽ Football detection and tracking
- 🎬 Cinematic camera movements
- ⏱️ Speed ramps and slow motion
- ✨ Advanced effects (motion blur, camera shake, flash, freeze frames)
- 🎯 Player tracking with smooth zoom
- 🎤 Auto-generated subtitles (Whisper)
- 📝 Animated text overlays with custom fonts
- 🎞️ Professional export (1080x1920, 30/60 FPS, H.264)

## Tech Stack

- **Python 3.12**
- **PySide6** - Modern desktop UI
- **OpenCV** - Video processing
- **Ultralytics YOLO** - Object detection
- **ByteTrack** - Object tracking
- **MoviePy** - Video editing
- **FFmpeg** - Media processing
- **NumPy** - Numerical computing

## Project Structure

```
ai-football-shorts-editor/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Application entry point
│   ├── ui/                     # User interface
│   │   ├── __init__.py
│   │   ├── main_window.py
│   │   ├── pages/
│   │   ├── widgets/
│   │   ├── dialogs/
│   │   └── styles/
│   ├── core/                   # Core video processing
│   │   ├── __init__.py
│   │   ├── video_reader.py
│   │   ├── video_writer.py
│   │   └── frame_processor.py
│   ├── ai/                     # AI models
│   │   ├── __init__.py
│   │   ├── detector.py         # YOLO detection
│   │   ├── tracker.py          # ByteTrack tracking
│   │   ├── ball_detector.py
│   │   └── subtitle_generator.py
│   ├── effects/                # Video effects
│   │   ├── __init__.py
│   │   ├── zoom.py
│   │   ├── motion_blur.py
│   │   ├── camera_shake.py
│   │   ├── flash.py
│   │   ├── freeze_frame.py
│   │   ├── speed_ramp.py
│   │   ├── slow_motion.py
│   │   └── goal_animation.py
│   ├── export/                 # Export functionality
│   │   ├── __init__.py
│   │   ├── exporter.py
│   │   ├── quality_presets.py
│   │   └── codec_manager.py
│   ├── models/                 # Pre-trained models
│   │   ├── __init__.py
│   │   └── model_manager.py
│   ├── config/                 # Configuration
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   └── constants.py
│   ├── utils/                  # Utilities
│   │   ├── __init__.py
│   │   ├── logger.py
│   │   ├── types.py
│   │   └── helpers.py
│   └── assets/                 # Application assets
│       ├── icons/
│       ├── fonts/
│       └── styles/
├── tests/
│   ├── __init__.py
│   ├── test_detector.py
│   ├── test_tracker.py
│   └── test_effects.py
├── requirements.txt
├── pyproject.toml
└── .gitignore
```

## Installation

```bash
# Clone repository
git clone https://github.com/azamroziboyev/shortvideo.git
cd shortvideo

# Create virtual environment
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
python -m app.main
```

## Development

### Code Quality
- Type hints throughout
- SOLID principles
- Comprehensive logging
- Unit tests

### Contributing
See CONTRIBUTING.md for guidelines.

## License
MIT
