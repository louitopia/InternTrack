import sqlite3

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget,
    QDialog,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QScrollArea
)

from database import get_connection

from ui_theme import (
    create_label,
    create_button,
    create_separator,
    load_stylesheet,
    set_window_icon
)


def get_student_profile(student_id):
    connection = get_connection()

    try:
        student = connection.execute("""
            SELECT
                id,
                first_name,
                last_name,
                student_id,
                email,
                program,
                year_level,
                contact_number,
                technical_skills,
                about_me,
                created_at
            FROM students
            WHERE id = ?
        """, (student_id,)).fetchone()

        return dict(student) if student else None

    finally:
        connection.close()


class StudentProfileDialog(QDialog):
    def __init__(self, student, parent=None):
        super().__init__(parent)

        self.student = None

        self.setObjectName("studentProfileDialog")

        self.setWindowTitle(
            "InternTrack | My Profile"
        )

        self.resize(780, 740)
        self.setMinimumSize(580, 480)

        set_window_icon(self)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        try:
            self.student = get_student_profile(
                student["id"]
            )

        except sqlite3.Error:
            self.student = None

        if self.student is None:
            main_layout.setContentsMargins(
                24, 24, 24, 24
            )

            main_layout.addWidget(
                create_label(
                    "Unable to retrieve your student profile.",
                    "profileSectionTitle",
                    word_wrap=True
                )
            )

            main_layout.addWidget(
                create_button(
                    "Close",
                    "outlineButton",
                    self.reject
                )
            )

            self.setStyleSheet(
                load_stylesheet("dashboard.qss")
                + load_stylesheet("profile.qss")
            )

            return

        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()

        content.setObjectName("profileContent")

        layout = QVBoxLayout(content)
        layout.setContentsMargins(26, 24, 26, 24)
        layout.setSpacing(16)

        layout.addWidget(
            self.create_profile_header()
        )

        layout.addWidget(
            self.create_personal_information()
        )

        layout.addWidget(
            self.create_academic_information()
        )

        layout.addWidget(
            self.create_professional_information()
        )

        layout.addStretch()

        self.scroll_area.setWidget(content)

        main_layout.addWidget(
            self.scroll_area, 1
        )

        main_layout.addWidget(
            self.create_footer()
        )

        self.setStyleSheet(
            load_stylesheet("dashboard.qss")
            + load_stylesheet("profile.qss")
        )

    def full_name(self):
        return (
            f'{self.student["first_name"]} '
            f'{self.student["last_name"]}'
        )

    def short_program(self, program):
        programs = {
            "Bachelor of Science in Computer Science":
                "BS Computer Science",

            "Bachelor of Science in Information Technology":
                "BS Information Technology",

            "Bachelor of Multimedia Arts":
                "Multimedia Arts",

            "Bachelor of Library and Information System":
                "Library and Information System",

            "Bachelor of Science in Entertainment and Multimedia Computing":
                "BS Entertainment & Multimedia"
        }

        return programs.get(program, program)

    def create_profile_header(self):
        panel = QFrame()

        panel.setObjectName("profileHeader")

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(24, 22, 24, 22)
        layout.setSpacing(20)

        initials = (
            self.student["first_name"][:1]
            + self.student["last_name"][:1]
        ).upper()

        avatar = create_label(
            initials,
            "profileAvatar",
            Qt.AlignmentFlag.AlignCenter
        )

        avatar.setFixedSize(84, 84)

        information = QVBoxLayout()
        information.setSpacing(6)

        information.addWidget(
            create_label(
                "STUDENT PROFILE",
                "profileEyebrow"
            )
        )

        information.addWidget(
            create_label(
                self.full_name(),
                "profileName",
                word_wrap=True
            )
        )

        academic_details = (
            f'{self.short_program(self.student["program"])}'
            f' · {self.student["year_level"]}'
        )

        information.addWidget(
            create_label(
                academic_details,
                "profileSubtitle",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                "University of Mindanao",
                "profileUniversity"
            )
        )

        layout.addWidget(
            avatar,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        layout.addLayout(information, 1)

        return panel

    def create_section(self, title):
        panel = QFrame()

        panel.setObjectName("profileSection")

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(22, 18, 22, 20)
        layout.setSpacing(12)

        layout.addWidget(
            create_label(
                title,
                "profileSectionTitle"
            )
        )

        layout.addWidget(
            create_separator()
        )

        return panel, layout

    def create_field(self, name, value):
        container = QWidget()

        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        layout.addWidget(
            create_label(
                name,
                "profileFieldLabel"
            )
        )

        text = str(value).strip() if value else ""

        value_label = create_label(
            text or "Not provided",
            "profileFieldValue"
            if text
            else "profileEmptyValue",
            word_wrap=True
        )

        value_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        layout.addWidget(value_label)

        return container

    def create_information_grid(self, fields):
        grid = QGridLayout()

        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(20)

        for index, (name, value) in enumerate(fields):
            grid.addWidget(
                self.create_field(name, value),
                index // 2,
                index % 2
            )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        return grid

    def create_personal_information(self):
        panel, layout = self.create_section(
            "Personal Information"
        )

        fields = [
            (
                "Full Name",
                self.full_name()
            ),
            (
                "Student ID",
                self.student["student_id"]
            ),
            (
                "University Email",
                self.student["email"]
            ),
            (
                "Contact Number",
                self.student["contact_number"]
            )
        ]

        layout.addLayout(
            self.create_information_grid(fields)
        )

        return panel

    def create_academic_information(self):
        panel, layout = self.create_section(
            "Academic Information"
        )

        fields = [
            (
                "University",
                "University of Mindanao"
            ),
            (
                "College",
                "College of Computing Education"
            ),
            (
                "Academic Program",
                self.student["program"]
            ),
            (
                "Year Level",
                self.student["year_level"]
            )
        ]

        layout.addLayout(
            self.create_information_grid(fields)
        )

        return panel

    def create_professional_information(self):
        panel, layout = self.create_section(
            "Professional Information"
        )

        layout.addWidget(
            self.create_field(
                "Technical Skills",
                self.student["technical_skills"]
            )
        )

        layout.addWidget(
            create_separator()
        )

        layout.addWidget(
            self.create_field(
                "About Me",
                self.student["about_me"]
            )
        )

        return panel

    def create_footer(self):
        footer = QFrame()

        footer.setObjectName("profileFooter")

        layout = QHBoxLayout(footer)
        layout.setContentsMargins(26, 12, 26, 12)
        layout.setSpacing(10)

        layout.addWidget(
            create_label(
                "Your student account information",
                "profileFooterLabel"
            )
        )

        layout.addStretch()

        close_button = create_button(
            "Close",
            "outlineButton",
            self.accept
        )

        close_button.setMinimumWidth(90)

        self.edit_button = create_button(
            "Edit Profile",
            "primaryButton"
        )

        self.edit_button.setMinimumWidth(120)

        self.edit_button.setEnabled(False)

        self.edit_button.setToolTip(
            "Profile editing will be available in the next update."
        )

        layout.addWidget(close_button)
        layout.addWidget(self.edit_button)

        return footer