"""Main application window."""

from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

try:
    from app.utils.logger import get_logger
    logger = get_logger(__name__)
except Exception as e:
    print(f"Warning: Logger initialization failed: {e}")
    logger = None


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self) -> None:
        """Initialize main window."""
        super().__init__()
        self.setWindowTitle("AI Football Shorts Editor")
        self.setGeometry(100, 100, 1400, 900)
        self.init_ui()
        if logger:
            logger.info("Main window initialized")

    def init_ui(self) -> None:
        """Initialize UI components."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()

        # Title
        title = QLabel("AI Football Shorts Editor")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        title.setFont(font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(title)

        # TODO: Add pages and navigation
        placeholder = QLabel("Welcome to AI Football Shorts Editor\n\nMore features coming soon...")
        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font.setPointSize(12)
        placeholder.setFont(font)
        layout.addWidget(placeholder)

        central_widget.setLayout(layout)

        # Set dark theme
        self.setStyleSheet(self._get_stylesheet())

    def _get_stylesheet(self) -> str:
        """Get application stylesheet.

        Returns:
            QSS stylesheet string
        """
        return """
        QMainWindow {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        QLabel {
            color: #ffffff;
        }
        QWidget {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        """
