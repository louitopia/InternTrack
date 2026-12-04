from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QPainter, QColor, QIcon
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton
)


BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

BACKGROUND_PATH = ASSETS_DIR / "um_background.webp"
LOGO_PATH = ASSETS_DIR / "interntrack_logo.png"

CAMPUS_OPACITY = 0.22

PRIMARY_COLOR = "#F5C518"
TEXT_COLOR = "#191B20"
MUTED_COLOR = "#676C76"
BACKGROUND_COLOR = "#F4F5F7"
BORDER_COLOR = "#DADDE3"

STATUS_COLORS = {
    "Pending": "#D9AA00",
    "Under Review": "#E99019",
    "Interview Scheduled": "#2583D8",
    "Accepted": "#19A86B",
    "Rejected": "#DC4149"
}


def load_stylesheet(filename):
    stylesheet = (
        BASE_DIR / filename
    ).read_text(encoding="utf-8")

    return stylesheet.replace(
        "assets/",
        ASSETS_DIR.as_posix() + "/"
    )


def create_label(
    value,
    object_name="",
    alignment=None,
    word_wrap=False
):
    label = QLabel(str(value))

    label.setTextFormat(
        Qt.TextFormat.PlainText
    )

    if object_name:
        label.setObjectName(object_name)

    if alignment is not None:
        label.setAlignment(alignment)

    label.setWordWrap(word_wrap)

    return label


def create_button(
    text,
    object_name="outlineButton",
    callback=None
):
    button = QPushButton(text)

    button.setObjectName(object_name)

    button.setCursor(
        Qt.CursorShape.PointingHandCursor
    )

    if callback is not None:
        button.clicked.connect(callback)

    return button


def create_separator(vertical=False):
    separator = QFrame()

    separator.setObjectName("uiSeparator")

    if vertical:
        separator.setFixedWidth(1)

    else:
        separator.setFixedHeight(1)

    return separator


def create_status_dot(status, size=10):
    dot = QFrame()

    dot.setFixedSize(size, size)

    color = STATUS_COLORS.get(
        status, "#888888"
    )

    dot.setStyleSheet(
        f"background-color: {color};"
        f"border-radius: {size // 2}px;"
        "border: none;"
    )

    return dot


def create_status_label(status):
    container = QWidget()

    layout = QHBoxLayout(container)

    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(8)

    dot = create_status_dot(status)

    label = create_label(
        status,
        "statusText"
    )

    layout.addStretch()

    layout.addWidget(
        dot,
        alignment=Qt.AlignmentFlag.AlignVCenter
    )

    layout.addWidget(label)

    layout.addStretch()

    return container


def create_footer():
    footer = QFrame()

    footer.setObjectName("workspaceFooter")

    footer.setFixedHeight(40)

    layout = QHBoxLayout(footer)

    layout.setContentsMargins(28, 0, 28, 0)
    layout.setSpacing(12)

    left = create_label(
        "INTERNTRACK / STUDENT WORKSPACE",
        "footerIdentity"
    )

    right = create_label(
        "© 2026 · Bingil's CS26 Project",
        "footerCopyright"
    )

    layout.addWidget(left)

    layout.addStretch()

    layout.addWidget(right)

    return footer


class CampusBackground(QWidget):
    def __init__(self, opacity=CAMPUS_OPACITY):
        super().__init__()

        self.opacity = opacity

        self.background = QPixmap(
            str(BACKGROUND_PATH)
        )

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        painter.fillRect(
            self.rect(),
            QColor(BACKGROUND_COLOR)
        )

        if not self.background.isNull():
            scaled = self.background.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation
            )

            x = (
                self.width() - scaled.width()
            ) // 2

            y = (
                self.height() - scaled.height()
            ) // 2

            painter.setOpacity(self.opacity)

            painter.drawPixmap(
                x, y, scaled
            )

            painter.setOpacity(1.0)

        painter.end()


class PageHeading(QFrame):
    def __init__(
        self,
        eyebrow,
        title,
        description
    ):
        super().__init__()

        self.setObjectName("workspaceHeading")

        layout = QVBoxLayout(self)

        layout.setContentsMargins(
            10, 12, 10, 12
        )

        layout.setSpacing(8)

        eyebrow_label = create_label(
            eyebrow,
            "workspaceEyebrow",
            Qt.AlignmentFlag.AlignCenter
        )

        title_label = create_label(
            title,
            "workspaceTitle",
            Qt.AlignmentFlag.AlignCenter
        )

        description_label = create_label(
            description,
            "workspaceSubtitle",
            Qt.AlignmentFlag.AlignCenter,
            True
        )

        accent = QFrame()

        accent.setObjectName("headingAccent")

        accent.setFixedSize(46, 4)

        layout.addWidget(eyebrow_label)
        layout.addWidget(title_label)

        layout.addWidget(
            accent,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(description_label)


def set_window_icon(window):
    if LOGO_PATH.exists():
        window.setWindowIcon(
            QIcon(str(LOGO_PATH))
        )