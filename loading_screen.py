from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QRegion
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QFrame,
    QVBoxLayout,
    QProgressBar
)

from ui_theme import (
    LOGO_PATH,
    apply_stylesheets,
    is_dark_mode
)


# LOADING SCREEN CLASS
class LoadingScreen(QWidget):
    # INITIALIZE COMPONENT
    def __init__(self):
        super().__init__()

        self.setObjectName("loadingScreen")

        self.build_interface()

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "loading_screen.qss"
        )

    # BUILD LOADING SCREEN
    def build_interface(self):
        center = Qt.AlignmentFlag.AlignCenter

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        layout.setSpacing(0)

        accent = QFrame()

        accent.setObjectName(
            "loadingAccent"
        )

        accent.setFixedHeight(3)

        layout.addWidget(accent)

        layout.addStretch(1)

        content = QWidget()

        content.setFixedWidth(460)

        # CREATE VERTICAL LAYOUT
        content_layout = QVBoxLayout(content)

        # SET LAYOUT MARGINS
        content_layout.setContentsMargins(
            20, 20, 20, 20
        )

        # SET LAYOUT SPACING
        content_layout.setSpacing(0)

        content_layout.setAlignment(center)

        self.logo = QLabel()

        self.logo.setObjectName(
            "loadingLogo"
        )

        self.logo.setFixedSize(84, 84)

        self.logo.setAlignment(center)

        # LOAD IMAGE
        pixmap = QPixmap(str(LOGO_PATH))

        if not pixmap.isNull():
            region = QRegion(pixmap.mask()).boundingRect()

            if not region.isEmpty():
                pixmap = pixmap.copy(region)

            self.logo.setPixmap(
                pixmap.scaled(
                    76,
                    76,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        content_layout.addWidget(
            self.logo,
            alignment=center
        )

        content_layout.addSpacing(18)

        self.title = QLabel()

        self.title.setObjectName(
            "loadingTitle"
        )

        self.title.setAlignment(center)

        self.title.setTextFormat(
            Qt.TextFormat.RichText
        )

        self.update_title()

        content_layout.addWidget(
            self.title,
            alignment=center
        )

        content_layout.addSpacing(10)

        subtitle = QLabel(
            "COLLEGE OF COMPUTING EDUCATION"
        )

        subtitle.setObjectName(
            "loadingSubtitle"
        )

        subtitle.setAlignment(center)

        content_layout.addWidget(
            subtitle,
            alignment=center
        )

        content_layout.addSpacing(38)

        # CREATE LOADING INDICATOR
        self.progress = QProgressBar()

        self.progress.setObjectName(
            "loadingProgress"
        )

        self.progress.setFixedSize(
            300, 5
        )

        self.progress.setTextVisible(False)

        # SET INPUT RANGE
        self.progress.setRange(0, 0)

        content_layout.addWidget(
            self.progress,
            alignment=center
        )

        content_layout.addSpacing(16)

        self.status = QLabel(
            "Preparing your workspace..."
        )

        self.status.setObjectName(
            "loadingStatus"
        )

        self.status.setAlignment(center)

        content_layout.addWidget(
            self.status,
            alignment=center
        )

        layout.addWidget(
            content,
            alignment=center
        )

        layout.addStretch(1)

        university = QLabel(
            "UNIVERSITY OF MINDANAO"
        )

        university.setObjectName(
            "loadingUniversity"
        )

        university.setAlignment(center)

        layout.addWidget(university)

        layout.addSpacing(28)

    # UPDATE TITLE COLOR
    def update_title(self):
        accent = (
            "#F5C518"
            if is_dark_mode()
            else "#D8A900"
        )

        self.title.setText(
            "Intern"
            f'<span style="color: {accent};">'
            "Track</span>"
        )

    # RESET LOADING SCREEN
    def reset(self):
        self.update_title()

        # SET INPUT RANGE
        self.progress.setRange(0, 0)

        self.status.setText(
            "Preparing your workspace..."
        )

    # UPDATE LOADING MESSAGE
    def set_status(self, message):
        self.status.setText(message)

    # COMPLETE LOADING PROCESS
    def complete(self):
        # SET INPUT RANGE
        self.progress.setRange(0, 100)

        # UPDATE VALUE
        self.progress.setValue(100)

        self.status.setText(
            "Workspace ready."
        )
