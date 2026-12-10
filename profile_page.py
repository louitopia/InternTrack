from ui_theme import apply_stylesheets

import sqlite3

from PyQt6.QtCore import Qt, pyqtSignal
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
from edit_profile import EditProfileDialog

from ui_theme import (
    create_label,
    create_button,
    create_separator,
    set_window_icon
)


# RETRIEVE STUDENT PROFILE
def get_student_profile(student_id):
    # CONNECT TO DATABASE
    connection = get_connection()

    # HANDLE POSSIBLE ERRORS
    try:
        # EXECUTE DATABASE QUERY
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
        # CLOSE DATABASE CONNECTION
        connection.close()


# STUDENT PROFILE DIALOG CLASS
class StudentProfileDialog(QDialog):
    profile_updated = pyqtSignal(dict)

    # INITIALIZE COMPONENT
    def __init__(self, student, parent=None):
        super().__init__(parent)

        self.student = None

        self.setObjectName("studentProfileDialog")

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | My Profile"
        )

        self.resize(780, 740)
        # SET MINIMUM WINDOW SIZE
        self.setMinimumSize(580, 480)

        set_window_icon(self)

        # CREATE VERTICAL LAYOUT
        self.main_layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        self.main_layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        self.main_layout.setSpacing(0)

        # HANDLE POSSIBLE ERRORS
        try:
            # LOAD STUDENT PROFILE
            self.student = get_student_profile(
                student["id"]
            )

        # HANDLE EXCEPTION
        except sqlite3.Error:
            self.student = None

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "profile.qss"
        )

        if self.student is None:
            # SET LAYOUT MARGINS
            self.main_layout.setContentsMargins(
                24, 24, 24, 24
            )

            self.main_layout.addWidget(
                create_label(
                    "Unable to retrieve your student profile.",
                    "profileSectionTitle",
                    word_wrap=True
                )
            )

            self.main_layout.addWidget(
                create_button(
                    "Close",
                    "outlineButton",
                    self.reject
                )
            )

            return

        # CREATE SCROLL AREA
        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.main_layout.addWidget(
            self.scroll_area, 1
        )

        self.main_layout.addWidget(
            self.create_footer()
        )

        self.refresh_profile()

    # RELOAD STUDENT INFORMATION
    def refresh_profile(self):
        old_content = self.scroll_area.takeWidget()

        if old_content is not None:
            old_content.deleteLater()

        content = QWidget()

        content.setObjectName("profileContent")

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(content)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(26, 24, 26, 24)
        # SET LAYOUT SPACING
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

    # FULL NAME
    def full_name(self):
        return (
            f'{self.student["first_name"]} '
            f'{self.student["last_name"]}'
        )

    # SHORT PROGRAM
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

    # CREATE PROFILE HEADER
    def create_profile_header(self):
        panel = QFrame()

        panel.setObjectName("profileHeader")

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(panel)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(24, 22, 24, 22)
        # SET LAYOUT SPACING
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

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()
        # SET LAYOUT SPACING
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

    # BUILD PROFILE SECTION
    def create_section(self, title):
        panel = QFrame()

        panel.setObjectName("profileSection")

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(panel)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(22, 18, 22, 20)
        # SET LAYOUT SPACING
        layout.setSpacing(12)

        layout.addWidget(
            create_label(
                title,
                "profileSectionTitle"
            )
        )

        layout.addWidget(create_separator())

        return panel, layout

    # CREATE FIELD
    def create_field(self, name, value):
        container = QWidget()

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(container)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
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

    # CREATE INFORMATION GRID
    def create_information_grid(self, fields):
        # CREATE GRID LAYOUT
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

    # CREATE PERSONAL INFORMATION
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

    # CREATE ACADEMIC INFORMATION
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

    # CREATE PROFESSIONAL INFORMATION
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

        layout.addWidget(create_separator())

        layout.addWidget(
            self.create_field(
                "About Me",
                self.student["about_me"]
            )
        )

        return panel

    # CREATE FOOTER
    def create_footer(self):
        footer = QFrame()

        footer.setObjectName("profileFooter")

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(footer)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(26, 12, 26, 12)
        # SET LAYOUT SPACING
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
            "primaryButton",
            self.open_edit_profile
        )

        self.edit_button.setMinimumWidth(120)

        layout.addWidget(close_button)
        layout.addWidget(self.edit_button)

        return footer

    # OPEN PROFILE EDITOR
    def open_edit_profile(self):
        dialog = EditProfileDialog(
            self.student,
            self
        )

        # CHECK DIALOG RESULT
        if dialog.exec() == QDialog.DialogCode.Accepted:
            if dialog.updated_student is not None:
                self.student = dialog.updated_student

                self.refresh_profile()

                # EMIT APPLICATION SIGNAL
                self.profile_updated.emit(
                    self.student
                )