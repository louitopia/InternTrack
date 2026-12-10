from ui_theme import apply_stylesheets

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


# LOGIN WINDOW CLASS
class LoginWindow(QWidget):
    login_successful = pyqtSignal(dict)

    # INITIALIZE COMPONENT
    def __init__(self):
        super().__init__()

        # SET WINDOW TITLE
        self.setWindowTitle("InternTrack | Login")
        self.resize(1280, 800)
        # SET MINIMUM WINDOW SIZE
        self.setMinimumSize(1100, 650)

        self.current_student = None

        # LOAD IMAGE
        self.background = QPixmap(
            str(ASSETS_DIR / "um_logo.webp")
        )

        # CREATE HORIZONTAL LAYOUT
        main_layout = QHBoxLayout(self)
        # SET LAYOUT MARGINS
        main_layout.setContentsMargins(85, 50, 85, 50)
        # SET LAYOUT SPACING
        main_layout.setSpacing(18)

        branding_panel = QWidget()
        branding_panel.setObjectName("brandingPanel")

        branding_panel.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground,
            True
        )

        # CREATE VERTICAL LAYOUT
        branding_layout = QVBoxLayout(branding_panel)
        # SET LAYOUT MARGINS
        branding_layout.setContentsMargins(25, 20, 25, 20)
        # SET LAYOUT SPACING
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

            # APPLY INTERFACE STYLING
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

        # CREATE VERTICAL LAYOUT
        login_layout = QVBoxLayout(login_panel)
        # SET LAYOUT MARGINS
        login_layout.setContentsMargins(35, 25, 35, 20)

        form_container = QWidget()
        form_container.setObjectName("formContainer")
        form_container.setFixedWidth(360)

        # CREATE VERTICAL LAYOUT
        form_layout = QVBoxLayout(form_container)
        # SET LAYOUT SPACING
        form_layout.setSpacing(12)

        portal_label = QLabel("CCE STUDENT PORTAL")
        portal_label.setObjectName("portalLabel")

        title = QLabel("Welcome back!")
        title.setObjectName("loginTitle")

        email_label = QLabel("University Email")
        email_label.setObjectName("fieldLabel")

        # CREATE INPUT FIELD
        self.email_input = QLineEdit()

        self.email_input.setPlaceholderText(
            "student@umindanao.edu.ph"
        )

        password_label = QLabel("Password")
        password_label.setObjectName("fieldLabel")

        # CREATE INPUT FIELD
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

        # CREATE BUTTON
        self.login_button = QPushButton("Login")
        self.login_button.setObjectName("primaryButton")

        self.login_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # CONNECT BUTTON SIGNAL
        self.login_button.clicked.connect(self.login)

        self.password_input.returnPressed.connect(
            self.login
        )

        # CREATE BUTTON
        self.register_button = QPushButton(
            "Create an account"
        )

        self.register_button.setObjectName("linkButton")

        self.register_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # CREATE HORIZONTAL LAYOUT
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


        login_layout.addStretch()

        login_layout.addWidget(
            form_container,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        login_layout.addStretch()

        main_layout.addWidget(branding_panel, 43)
        main_layout.addWidget(login_panel, 57)

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "styles.qss"
        )

    # LOAD LOGO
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
                # LOAD IMAGE
                pixmap = QPixmap(str(path))

                if not pixmap.isNull():
                    return pixmap

        return QPixmap()

    # PAINT EVENT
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

    # TOGGLE PASSWORD VISIBILITY
    def toggle_password(self, checked):
        if checked:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Normal
            )

        else:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Password
            )

    # VALIDATE LOGIN CREDENTIALS
    def login(self):
        self.current_student = None

        # GET USER INPUT
        email = self.email_input.text().strip().lower()
        password = self.password_input.text()

        # CHECK PASSWORD REQUIREMENTS
        if not email or not password.strip():
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Login Failed",
                "Please complete all fields."
            )
            return

        # HANDLE POSSIBLE ERRORS
        try:
            # VERIFY LOGIN CREDENTIALS
            student = authenticate_student(
                email,
                password
            )

        # HANDLE EXCEPTION
        except sqlite3.Error:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Database Error",
                "Unable to access the database."
            )
            return

        if student is None:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Login Failed",
                "Invalid email or password."
            )
            return

        self.current_student = student

        self.password_input.clear()
        self.show_password.setChecked(False)

        # EMIT APPLICATION SIGNAL
        self.login_successful.emit(student)


# START APPLICATION
if __name__ == "__main__":
    initialize_database()

    app = QApplication(sys.argv)

    window = LoginWindow()

    # SHOW RESULT
    def show_result(student):
        # DISPLAY INFORMATION MESSAGE
        QMessageBox.information(
            window,
            "Login Successful",
            f"Welcome, {student['first_name']}!"
        )

    window.login_successful.connect(show_result)

    window.show()

    # OPEN MODAL DIALOG
    sys.exit(app.exec())