"""Application entry point."""

import sys
from pathlib import Path

# Add app directory to path
app_dir = Path(__file__).parent
sys.path.insert(0, str(app_dir.parent))

try:
    from PySide6.QtWidgets import QApplication
    from PySide6.QtCore import QCoreApplication
    from app.ui.main_window import MainWindow
    from app.utils.logger import get_logger

    logger = get_logger(__name__)

except ImportError as e:
    print(f\"Error importing dependencies: {e}\")
    print(\"Please install requirements: pip install -r requirements.txt\")
    sys.exit(1)


def main() -> None:
    \"\"\"Launch the application.\"\"\"
    try:
        # Initialize Qt application
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        # Set application metadata
        QCoreApplication.setApplicationName(\"AI Football Shorts Editor\")
        QCoreApplication.setApplicationVersion(\"0.1.0\")

        # Create and show main window
        window = MainWindow()
        window.show()

        logger.info(\"Application started successfully\")
        sys.exit(app.exec())

    except Exception as e:
        logger.error(f\"Failed to start application: {e}\", exc_info=True)
        sys.exit(1)


if __name__ == \"__main__\":
    main()
