from pathlib import Path
from weakref import WeakKeyDictionary

from PyQt6.QtCore import Qt, QSettings
from PyQt6.QtGui import QPixmap, QPainter, QColor, QIcon, QPalette
from PyQt6.QtWidgets import (
    QApplication,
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


_theme = "light"
_themed_widgets = WeakKeyDictionary()
_light_palette = None


# IS DARK MODE
def is_dark_mode():
    return _theme == "dark"


# THEME SETTINGS
def theme_settings():
    return QSettings("InternTrack", "InternTrack")


# LOAD STYLESHEET
def load_stylesheet(filename):
    path = BASE_DIR / filename

    # CHECK CURRENT THEME
    if is_dark_mode():
        dark_path = path.with_name(
            path.stem + "_dark" + path.suffix
        )

        if dark_path.exists():
            path = dark_path

    return path.read_text(
        encoding="utf-8"
    ).replace(
        "assets/",
        ASSETS_DIR.as_posix() + "/"
    )


# APPLY INTERFACE STYLING
def apply_stylesheets(widget, *filenames):
    _themed_widgets[widget] = filenames

    # APPLY INTERFACE STYLING
    widget.setStyleSheet(
        "\n".join(
            load_stylesheet(filename)
            for filename in filenames
        )
    )


# APPLY SELECTED THEME
def set_theme(mode):
    global _theme, _light_palette

    app = QApplication.instance()

    if app is None:
        return

    if _light_palette is None:
        _light_palette = QPalette(
            app.palette()
        )

    _theme = "dark" if mode == "dark" else "light"

    # UPDATE VALUE
    theme_settings().setValue(
        "appearance",
        _theme
    )

    palette = QPalette(_light_palette)

    # CHECK CURRENT THEME
    if is_dark_mode():
        colors = {
            "Window": "#20242C",
            "WindowText": "#F1F3F6",
            "Base": "#20242C",
            "AlternateBase": "#292F39",
            "Text": "#F1F3F6",
            "Button": "#292F39",
            "ButtonText": "#F1F3F6",
            "Highlight": "#F5C518",
            "HighlightedText": "#191B20",
            "ToolTipBase": "#292F39",
            "ToolTipText": "#F1F3F6",
            "PlaceholderText": "#ADB8C8"
        }

        for role, color in colors.items():
            palette.setColor(
                getattr(QPalette.ColorRole, role),
                QColor(color)
            )

        disabled_roles = (
            QPalette.ColorRole.Text,
            QPalette.ColorRole.WindowText,
            QPalette.ColorRole.ButtonText
        )

        for role in disabled_roles:
            palette.setColor(
                QPalette.ColorGroup.Disabled,
                role,
                QColor("#8993A3")
            )

    app.setPalette(palette)

    # UPDATE INTERFACE COMPONENTS
    for widget, files in list(
        _themed_widgets.items()
    ):
        # HANDLE POSSIBLE ERRORS
        try:
            # APPLY INTERFACE STYLING
            widget.setStyleSheet(
                "\n".join(
                    load_stylesheet(filename)
                    for filename in files
                )
            )

            widget.update()

        # HANDLE EXCEPTION
        except RuntimeError:
            _themed_widgets.pop(
                widget,
                None
            )

    # UPDATE INTERFACE COMPONENTS
    for widget in app.allWidgets():
        if isinstance(widget, CampusBackground):
            widget.update()


# LOAD SAVED THEME
def initialize_theme():
    saved_theme = theme_settings().value(
        "appearance",
        "light"
    )

    set_theme(saved_theme)


# SWITCH BETWEEN LIGHT AND DARK MODE
def toggle_theme():
    set_theme(
        "light" if is_dark_mode() else "dark"
    )


# CREATE STYLED LABEL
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


# CREATE STYLED BUTTON
def create_button(
    text,
    object_name="outlineButton",
    callback=None
):
    # CREATE BUTTON
    button = QPushButton(text)

    button.setObjectName(object_name)

    button.setCursor(
        Qt.CursorShape.PointingHandCursor
    )

    if callback is not None:
        # CONNECT BUTTON SIGNAL
        button.clicked.connect(callback)

    return button


# CREATE INTERFACE SEPARATOR
def create_separator(vertical=False):
    separator = QFrame()

    separator.setObjectName("uiSeparator")

    if vertical:
        separator.setFixedWidth(1)

    else:
        separator.setFixedHeight(1)

    return separator


# CREATE STATUS INDICATOR
def create_status_dot(status, size=10):
    dot = QFrame()

    dot.setFixedSize(size, size)

    color = STATUS_COLORS.get(
        status,
        "#888888"
    )

    # APPLY INTERFACE STYLING
    dot.setStyleSheet(
        f"background-color: {color};"
        f"border-radius: {size // 2}px;"
        "border: none;"
    )

    return dot


# DISPLAY APPLICATION STATUS
def create_status_label(status):
    container = QWidget()

    # CREATE HORIZONTAL LAYOUT
    layout = QHBoxLayout(container)

    # SET LAYOUT MARGINS
    layout.setContentsMargins(0, 0, 0, 0)
    # SET LAYOUT SPACING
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


# CAMPUS BACKGROUND CLASS
class CampusBackground(QWidget):
    # INITIALIZE COMPONENT
    def __init__(self, opacity=CAMPUS_OPACITY):
        super().__init__()

        self.opacity = opacity

        # LOAD IMAGE
        self.background = QPixmap(
            str(BACKGROUND_PATH)
        )

    # PAINT EVENT
    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        background_color = (
            "#14171D"
            if is_dark_mode()
            else BACKGROUND_COLOR
        )

        painter.fillRect(
            self.rect(),
            QColor(background_color)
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

            opacity = (
                min(self.opacity, 0.10)
                if is_dark_mode()
                else self.opacity
            )

            painter.setOpacity(opacity)

            painter.drawPixmap(
                x,
                y,
                scaled
            )

            painter.setOpacity(1.0)

        painter.end()


# PAGE HEADING CLASS
class PageHeading(QFrame):
    # INITIALIZE COMPONENT
    def __init__(
        self,
        eyebrow,
        title,
        description
    ):
        super().__init__()

        self.setObjectName("workspaceHeading")

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            10, 12, 10, 12
        )

        # SET LAYOUT SPACING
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


# SET WINDOW ICON
def set_window_icon(window):
    if LOGO_PATH.exists():
        window.setWindowIcon(
            QIcon(str(LOGO_PATH))
        )