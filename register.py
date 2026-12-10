from password_validation import (
    PASSWORD_RULES,
    password_checks,
    validate_password,
    password_error
)

from ui_theme import apply_stylesheets

import sys
import re
import sqlite3
from pathlib import Path

from PyQt6.QtCore import Qt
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
    QCheckBox,
    QComboBox,
    QScrollArea
)

from database import create_student, initialize_database


BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"


# REGISTER WINDOW CLASS
class RegisterWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("InternTrack | Registration")
        self.resize(1280, 800)
        self.setMinimumSize(1100, 650)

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
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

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

        university = QLabel("UNIVERSITY OF MINDANAO")
        university.setObjectName("university")

        college = QLabel("COLLEGE OF COMPUTING EDUCATION")
        college.setObjectName("college")

        brand_title = QLabel("InternTrack.")
        brand_title.setObjectName("brandTitle")

        brand_subtitle = QLabel("Begin your journey.")
        brand_subtitle.setObjectName("brandSubtitle")

        brand_description = QLabel(
            "Your next opportunity awaits.\n"
            "Take the first step today."
        )
        brand_description.setObjectName("brandDescription")

        branding_layout.addStretch()

        for widget in [
            logo,
            university,
            college,
            brand_title,
            brand_subtitle,
            brand_description
        ]:
            widget.setAlignment(Qt.AlignmentFlag.AlignCenter)

            branding_layout.addWidget(
                widget,
                alignment=Qt.AlignmentFlag.AlignCenter
            )

        branding_layout.addStretch()

        spirit = QLabel("THE TROJAN SPIRIT")
        spirit.setObjectName("trojanSpirit")
        spirit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        branding_layout.addWidget(spirit)

        register_panel = QWidget()
        register_panel.setObjectName("loginPanel")
        register_panel.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground,
            True
        )

        register_layout = QVBoxLayout(register_panel)
        register_layout.setContentsMargins(30, 20, 30, 20)

        scroll_area = QScrollArea()
        scroll_area.setObjectName("registerScroll")
        scroll_area.setWidgetResizable(True)

        scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        form_container = QWidget()
        form_container.setObjectName("formContainer")

        form_layout = QVBoxLayout(form_container)
        form_layout.setContentsMargins(10, 5, 10, 5)
        form_layout.setSpacing(8)

        portal_label = QLabel("JOIN INTERNTRACK")
        portal_label.setObjectName("portalLabel")

        title = QLabel("Create your account")
        title.setObjectName("registerTitle")

        subtitle = QLabel(
            "Register using your umindanao email."
        )
        subtitle.setObjectName("registerSubtitle")

        first_name_label = QLabel("First Name")
        first_name_label.setObjectName("fieldLabel")

        self.first_name_input = QLineEdit()
        self.first_name_input.setObjectName("registerInput")
        self.first_name_input.setPlaceholderText("First name")

        last_name_label = QLabel("Last Name")
        last_name_label.setObjectName("fieldLabel")

        self.last_name_input = QLineEdit()
        self.last_name_input.setObjectName("registerInput")
        self.last_name_input.setPlaceholderText("Last name")

        first_name_layout = QVBoxLayout()
        first_name_layout.setSpacing(5)
        first_name_layout.addWidget(first_name_label)
        first_name_layout.addWidget(self.first_name_input)

        last_name_layout = QVBoxLayout()
        last_name_layout.setSpacing(5)
        last_name_layout.addWidget(last_name_label)
        last_name_layout.addWidget(self.last_name_input)

        name_layout = QHBoxLayout()
        name_layout.setSpacing(10)
        name_layout.addLayout(first_name_layout)
        name_layout.addLayout(last_name_layout)

        student_id_label = QLabel("Student ID")
        student_id_label.setObjectName("fieldLabel")

        self.student_id_input = QLineEdit()
        self.student_id_input.setObjectName("registerInput")
        self.student_id_input.setPlaceholderText(
            "Enter your student ID"
        )

        email_label = QLabel("University Email")
        email_label.setObjectName("fieldLabel")

        self.email_input = QLineEdit()
        self.email_input.setObjectName("registerInput")
        self.email_input.setPlaceholderText(
            "student@umindanao.edu.ph"
        )

        program_label = QLabel("Program")
        program_label.setObjectName("fieldLabel")

        self.program_input = QComboBox()
        self.program_input.setPlaceholderText(
            "Select your program"
        )

        self.program_input.addItems([
            "Bachelor of Science in Computer Science",
            "Bachelor of Science in Information Technology",
            "Bachelor of Multimedia Arts",
            "Bachelor of Library and Information System",
            "Bachelor of Science in Entertainment and Multimedia Computing"
        ])

        self.program_input.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )

        self.program_input.setMinimumContentsLength(15)
        self.program_input.setCurrentIndex(-1)
        self.program_input.setMaxVisibleItems(5)

        self.program_input.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.program_input.view().setTextElideMode(
            Qt.TextElideMode.ElideNone
        )

        longest_program = max(
            [
                self.program_input.itemText(i)
                for i in range(self.program_input.count())
            ],
            key=lambda text: self.program_input.fontMetrics()
            .horizontalAdvance(text)
        )

        self.program_input.view().setMinimumWidth(
            self.program_input.fontMetrics()
            .horizontalAdvance(longest_program) + 60
        )

        self.program_input.currentTextChanged.connect(
            self.program_input.setToolTip
        )

        year_label = QLabel("Year Level")
        year_label.setObjectName("fieldLabel")

        self.year_input = QComboBox()
        self.year_input.setPlaceholderText("Select year")

        self.year_input.addItems([
            "First Year",
            "Second Year",
            "Third Year",
            "Fourth Year",
            "Fifth Year"
        ])

        self.year_input.setCurrentIndex(-1)
        self.year_input.setMaxVisibleItems(5)

        self.year_input.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        program_layout = QVBoxLayout()
        program_layout.setSpacing(5)
        program_layout.addWidget(program_label)
        program_layout.addWidget(self.program_input)

        year_layout = QVBoxLayout()
        year_layout.setSpacing(5)
        year_layout.addWidget(year_label)
        year_layout.addWidget(self.year_input)

        academic_layout = QHBoxLayout()
        academic_layout.setSpacing(10)
        academic_layout.addLayout(program_layout, 7)
        academic_layout.addLayout(year_layout, 3)

        password_label = QLabel("Password")
        password_label.setObjectName("fieldLabel")

        self.password_input = QLineEdit()
        self.password_input.setObjectName("registerInput")
        self.password_input.setPlaceholderText(
            "Create password"
        )

        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        confirm_label = QLabel("Confirm Password")
        confirm_label.setObjectName("fieldLabel")

        self.confirm_input = QLineEdit()
        self.confirm_input.setObjectName("registerInput")
        self.confirm_input.setPlaceholderText(
            "Confirm password"
        )

        self.confirm_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        password_layout = QVBoxLayout()
        password_layout.setSpacing(5)
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_input)

        confirm_layout = QVBoxLayout()
        confirm_layout.setSpacing(5)
        confirm_layout.addWidget(confirm_label)
        confirm_layout.addWidget(self.confirm_input)

        passwords_layout = QHBoxLayout()
        passwords_layout.setSpacing(10)
        passwords_layout.addLayout(password_layout)
        passwords_layout.addLayout(confirm_layout)

        self.show_password = QCheckBox("Show passwords")

        self.show_password.toggled.connect(
            self.toggle_password
        )

        self.create_button = QPushButton("Create Account")
        self.create_button.setObjectName("primaryButton")

        self.create_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.create_button.clicked.connect(self.register)

        self.login_button = QPushButton("Login")
        self.login_button.setObjectName("linkButton")

        self.login_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        login_link_layout = QHBoxLayout()

        login_link_layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        login_link_layout.addWidget(
            QLabel("Already have an account?")
        )

        login_link_layout.addWidget(self.login_button)

        form_layout.addWidget(portal_label)
        form_layout.addWidget(title)
        form_layout.addWidget(subtitle)
        form_layout.addSpacing(8)
        form_layout.addLayout(name_layout)
        form_layout.addWidget(student_id_label)
        form_layout.addWidget(self.student_id_input)
        form_layout.addWidget(email_label)
        form_layout.addWidget(self.email_input)
        form_layout.addLayout(academic_layout)
        form_layout.addLayout(passwords_layout)

        # PASSWORD REQUIREMENTS CHECKLIST
        self.password_requirements = QWidget()

        self.password_requirements.setObjectName(
            "passwordRequirements"
        )

        requirements_layout = QVBoxLayout(
            self.password_requirements
        )

        requirements_layout.setContentsMargins(
            12, 10, 12, 10
        )

        requirements_layout.setSpacing(4)

        requirements_title = QLabel(
            "Password requirements"
        )

        requirements_title.setObjectName(
            "passwordRequirementsTitle"
        )

        requirements_layout.addWidget(
            requirements_title
        )

        self.password_rule_labels = []

        for rule in PASSWORD_RULES:

            label = QLabel("○  " + rule)

            label.setObjectName("passwordRule")
            label.setProperty("valid", False)
            label.setWordWrap(True)

            requirements_layout.addWidget(label)

            self.password_rule_labels.append(label)

        self.password_input.textChanged.connect(
            self.update_password_requirements
        )

        self.update_password_requirements(
            self.password_input.text()
        )

        form_layout.addWidget(
            self.password_requirements
        )
        form_layout.addWidget(self.show_password)
        form_layout.addSpacing(6)
        form_layout.addWidget(self.create_button)
        form_layout.addLayout(login_link_layout)
        form_layout.addStretch()

        scroll_area.setWidget(form_container)


        register_layout.addWidget(scroll_area)

        main_layout.addWidget(branding_panel, 43)
        main_layout.addWidget(register_panel, 57)

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "styles.qss"
        )

    # LOAD LOGO
    def load_logo(self, filename):
        for extension in [".png", ".webp", ".jpg", ".jpeg"]:
            path = ASSETS_DIR / (filename + extension)

            if path.exists():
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

            self.confirm_input.setEchoMode(
                QLineEdit.EchoMode.Normal
            )

        else:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Password
            )

            self.confirm_input.setEchoMode(
                QLineEdit.EchoMode.Password
            )

    # REGISTER STUDENT ACCOUNT

    # UPDATE PASSWORD CHECKLIST
    def update_password_requirements(self, password):

        results = password_checks(password)

        for label, rule, valid in zip(
            self.password_rule_labels,
            PASSWORD_RULES,
            results
        ):

            symbol = "✓" if valid else "○"

            label.setText(
                f"{symbol}  {rule}"
            )

            label.setProperty("valid", valid)

            label.style().unpolish(label)
            label.style().polish(label)
            label.update()

    def register(self):
        # GET USER INPUT
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        student_id = self.student_id_input.text().strip()
        email = self.email_input.text().strip().lower()

        program = self.program_input.currentText()
        year_level = self.year_input.currentText()

        password = self.password_input.text()
        confirm_password = self.confirm_input.text()

        # CHECK PASSWORD REQUIREMENTS
        if (
            not first_name
            or not last_name
            or not student_id
            or not email
            or self.program_input.currentIndex() == -1
            or self.year_input.currentIndex() == -1
            or not password.strip()
            or not confirm_password.strip()
        ):
            QMessageBox.warning(
                self,
                "Registration Failed",
                "Please complete all fields."
            )
            return

        # CHECK EMAIL INPUT
        if not re.fullmatch(
            r"[^@\s]+@umindanao\.edu\.ph",
            email
        ):
            QMessageBox.warning(
                self,
                "Invalid Email",
                "Please use your umindanao email address."
            )
            return

        # CHECK PASSWORD REQUIREMENTS
        # VALIDATE PASSWORD REQUIREMENTS
        if not validate_password(password):

            QMessageBox.warning(
                self,
                "Invalid Password",
                password_error(password)
            )

            self.password_input.setFocus()

            return

        # CHECK PASSWORD REQUIREMENTS
        if password != confirm_password:
            QMessageBox.warning(
                self,
                "Password Mismatch",
                "Passwords do not match."
            )
            return

        try:
            # SAVE STUDENT ACCOUNT
            success, message = create_student(
                first_name,
                last_name,
                student_id,
                email,
                program,
                year_level,
                password
            )

        # HANDLE EXCEPTION
        except sqlite3.Error:
            QMessageBox.warning(
                self,
                "Database Error",
                "Unable to access the database."
            )
            return

        if success:
            QMessageBox.information(
                self,
                "Registration Successful",
                message
            )

            self.clear_fields()
            self.login_button.click()

        else:
            QMessageBox.warning(
                self,
                "Registration Failed",
                message
            )

    # CLEAR REGISTRATION FIELDS
    def clear_fields(self):
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.student_id_input.clear()
        self.email_input.clear()
        self.program_input.setCurrentIndex(-1)
        self.year_input.setCurrentIndex(-1)
        self.password_input.clear()
        self.confirm_input.clear()
        self.show_password.setChecked(False)


# START APPLICATION
if __name__ == "__main__":
    initialize_database()

    app = QApplication(sys.argv)

    window = RegisterWindow()
    window.show()

    sys.exit(app.exec())