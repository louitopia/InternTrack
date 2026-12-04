import sys
import sqlite3
from pathlib import Path

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap, QPainter, QColor
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QCheckBox
)

from database import (
    authenticate_student,
    initialize_database
)


BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"


class LoginWindow(QWidget):
    login_successful = pyqtSignal(dict)

    def __init__(self):
        super().__init__()

        self.setWindowTitle("InternTrack | Login")
        self.resize(1280, 800)
        self.setMinimumSize(1100, 650)

        self.current_student = None

        self.background = QPixmap(
            str(ASSETS_DIR / "um_logo.webp")
        )

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(85, 50, 85, 50)
        main_layout.setSpacing(18)

        branding_panel = QWidget()
        branding_panel.setObjectName("brandingPanel")

        branding_panel.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground,
            True
        )

        branding_layout = QVBoxLayout(branding_panel)
        branding_layout.setContentsMargins(25, 20, 25, 20)
        branding_layout.setSpacing(10)

        logo = QLabel()
        logo.setFixedSize(125, 125)

        logo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        pixmap = self.load_logo("cce_logo")

        if not pixmap.isNull():
            logo.setPixmap(
                pixmap.scaled(
                    125,
                    125,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        else:
            logo.setText("CCE")

            logo.setStyleSheet(
                "color: #F5C518;"
                "font-size: 28px;"
                "font-weight: bold;"
            )

        university = QLabel(
            "UNIVERSITY OF MINDANAO"
        )

        university.setObjectName("university")

        college = QLabel(
            "COLLEGE OF COMPUTING EDUCATION"
        )

        college.setObjectName("college")

        brand_title = QLabel("InternTrack.")
        brand_title.setObjectName("brandTitle")

        brand_subtitle = QLabel(
            "Your future starts here."
        )

        brand_subtitle.setObjectName("brandSubtitle")

        brand_description = QLabel(
            "Discover opportunities.\n"
            "Track applications. Build your career."
        )

        brand_description.setObjectName(
            "brandDescription"
        )

        branding_layout.addStretch()

        for widget in [
            logo,
            university,
            college,
            brand_title,
            brand_subtitle,
            brand_description
        ]:
            widget.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            branding_layout.addWidget(
                widget,
                alignment=Qt.AlignmentFlag.AlignCenter
            )

        branding_layout.addStretch()

        trojan_pixmap = self.load_logo("trojan_logo")

        if not trojan_pixmap.isNull():
            trojan_logo = QLabel()

            trojan_logo.setPixmap(
                trojan_pixmap.scaled(
                    75,
                    75,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

            trojan_logo.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            branding_layout.addWidget(trojan_logo)

        spirit = QLabel("THE TROJAN SPIRIT")
        spirit.setObjectName("trojanSpirit")

        spirit.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        branding_layout.addWidget(spirit)

        login_panel = QWidget()
        login_panel.setObjectName("loginPanel")

        login_panel.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground,
            True
        )

        login_layout = QVBoxLayout(login_panel)
        login_layout.setContentsMargins(35, 25, 35, 20)

        form_container = QWidget()
        form_container.setObjectName("formContainer")
        form_container.setFixedWidth(360)

        form_layout = QVBoxLayout(form_container)
        form_layout.setSpacing(12)

        portal_label = QLabel("CCE STUDENT PORTAL")
        portal_label.setObjectName("portalLabel")

        title = QLabel("Welcome back!")
        title.setObjectName("loginTitle")

        email_label = QLabel("University Email")
        email_label.setObjectName("fieldLabel")

        self.email_input = QLineEdit()

        self.email_input.setPlaceholderText(
            "student@umindanao.edu.ph"
        )

        password_label = QLabel("Password")
        password_label.setObjectName("fieldLabel")

        self.password_input = QLineEdit()

        self.password_input.setPlaceholderText(
            "Enter your password"
        )

        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.show_password = QCheckBox(
            "Show password"
        )

        self.show_password.toggled.connect(
            self.toggle_password
        )

        self.login_button = QPushButton("Login")
        self.login_button.setObjectName("primaryButton")

        self.login_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.login_button.clicked.connect(self.login)

        self.password_input.returnPressed.connect(
            self.login
        )

        self.register_button = QPushButton(
            "Create an account"
        )

        self.register_button.setObjectName("linkButton")

        self.register_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        register_layout = QHBoxLayout()

        register_layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        register_layout.addWidget(
            QLabel("Don't have an account?")
        )

        register_layout.addWidget(
            self.register_button
        )

        form_layout.addWidget(portal_label)
        form_layout.addWidget(title)
        form_layout.addSpacing(16)
        form_layout.addWidget(email_label)
        form_layout.addWidget(self.email_input)
        form_layout.addWidget(password_label)
        form_layout.addWidget(self.password_input)
        form_layout.addWidget(self.show_password)
        form_layout.addSpacing(6)
        form_layout.addWidget(self.login_button)
        form_layout.addLayout(register_layout)

        footer = QLabel(
            "InternTrack © 2026 · Bingil's CS26 Project"
        )

        footer.setObjectName("footer")

        footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        login_layout.addStretch()

        login_layout.addWidget(
            form_container,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        login_layout.addStretch()
        login_layout.addWidget(footer)

        main_layout.addWidget(branding_panel, 43)
        main_layout.addWidget(login_panel, 57)

        with open(
            BASE_DIR / "styles.qss",
            "r",
            encoding="utf-8"
        ) as file:
            stylesheet = file.read()

        stylesheet = stylesheet.replace(
            "assets/chevron_down.svg",
            (ASSETS_DIR / "chevron_down.svg").as_posix()
        )

        self.setStyleSheet(stylesheet)

    def load_logo(self, filename):
        for extension in [
            ".png",
            ".webp",
            ".jpg",
            ".jpeg"
        ]:
            path = ASSETS_DIR / (
                filename + extension
            )

            if path.exists():
                pixmap = QPixmap(str(path))

                if not pixmap.isNull():
                    return pixmap

        return QPixmap()

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.fillRect(
            self.rect(),
            QColor("#111111")
        )

        if not self.background.isNull():
            scaled_background = self.background.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation
            )

            x = (
                self.width() - scaled_background.width()
            ) // 2

            y = (
                self.height() - scaled_background.height()
            ) // 2

            painter.drawPixmap(
                x,
                y,
                scaled_background
            )

        painter.fillRect(
            self.rect(),
            QColor(0, 0, 0, 25)
        )

        painter.end()

    def toggle_password(self, checked):
        if checked:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Normal
            )

        else:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Password
            )

    def login(self):
        self.current_student = None

        email = self.email_input.text().strip().lower()
        password = self.password_input.text()

        if not email or not password.strip():
            QMessageBox.warning(
                self,
                "Login Failed",
                "Please complete all fields."
            )
            return

        try:
            student = authenticate_student(
                email,
                password
            )

        except sqlite3.Error:
            QMessageBox.warning(
                self,
                "Database Error",
                "Unable to access the database."
            )
            return

        if student is None:
            QMessageBox.warning(
                self,
                "Login Failed",
                "Invalid email or password."
            )
            return

        self.current_student = student

        self.password_input.clear()
        self.show_password.setChecked(False)

        self.login_successful.emit(student)


if __name__ == "__main__":
    initialize_database()

    app = QApplication(sys.argv)

    window = LoginWindow()

    def show_result(student):
        QMessageBox.information(
            window,
            "Login Successful",
            f"Welcome, {student['first_name']}!"
        )

    window.login_successful.connect(show_result)

    window.show()

    sys.exit(app.exec())