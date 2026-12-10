from ui_theme import apply_stylesheets

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget,
    QDialog,
    QFrame,
    QLineEdit,
    QComboBox,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QScrollArea,
    QMessageBox
)

from profile_updates import (
    PROGRAMS,
    YEAR_LEVELS,
    update_student_profile
)

from ui_theme import (
    create_label,
    create_button,
    create_separator,
    set_window_icon
)


# EDIT PROFILE DIALOG CLASS
class EditProfileDialog(QDialog):
    # INITIALIZE COMPONENT
    def __init__(self, student, parent=None):
        super().__init__(parent)

        self.student = student
        self.updated_student = None

        self.setObjectName("editProfileDialog")

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Edit Profile"
        )

        self.resize(780, 760)
        # SET MINIMUM WINDOW SIZE
        self.setMinimumSize(580, 480)

        set_window_icon(self)

        # CREATE VERTICAL LAYOUT
        main_layout = QVBoxLayout(self)
        # SET LAYOUT MARGINS
        main_layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
        main_layout.setSpacing(0)

        # CREATE SCROLL AREA
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()
        content.setObjectName("editProfileContent")

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(content)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(26, 24, 26, 24)
        # SET LAYOUT SPACING
        layout.setSpacing(16)

        layout.addWidget(
            self.create_header()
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

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "profile.qss"
        )

        self.populate_fields()

    # CREATE HEADER
    def create_header(self):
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
        information.setSpacing(7)

        information.addWidget(
            create_label(
                "ACCOUNT SETTINGS",
                "profileEyebrow"
            )
        )

        information.addWidget(
            create_label(
                "Edit Profile",
                "profileName"
            )
        )

        information.addWidget(
            create_label(
                "Manage your personal, academic, "
                "and professional information.",
                "profileSubtitle",
                word_wrap=True
            )
        )

        layout.addWidget(avatar)
        layout.addLayout(information, 1)

        return panel

    # CREATE SECTION
    def create_section(self, title):
        panel = QFrame()

        panel.setObjectName("profileSection")

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(panel)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(22, 18, 22, 20)
        # SET LAYOUT SPACING
        layout.setSpacing(14)

        layout.addWidget(
            create_label(
                title,
                "profileSectionTitle"
            )
        )

        layout.addWidget(create_separator())

        return panel, layout

    # CREATE FIELD
    def create_field(self, title, widget):
        container = QWidget()

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(container)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
        layout.setSpacing(6)

        label = create_label(
            title,
            "editProfileFieldLabel"
        )

        label.setBuddy(widget)

        layout.addWidget(label)
        layout.addWidget(widget)

        return container

    # CREATE PERSONAL INFORMATION
    def create_personal_information(self):
        panel, layout = self.create_section(
            "Personal Information"
        )

        # CREATE INPUT FIELD
        self.first_name_input = QLineEdit()
        self.first_name_input.setMaxLength(80)

        self.last_name_input = QLineEdit()
        self.last_name_input.setMaxLength(80)

        # CREATE INPUT FIELD
        self.student_id_input = QLineEdit()
        # PREVENT FIELD EDITING
        self.student_id_input.setReadOnly(True)

        self.email_input = QLineEdit()
        self.email_input.setReadOnly(True)

        # CREATE INPUT FIELD
        self.contact_input = QLineEdit()
        self.contact_input.setMaxLength(25)

        self.contact_input.setPlaceholderText(
            "09XXXXXXXXX"
        )

        fields = [
            (
                "First Name *",
                self.first_name_input
            ),
            (
                "Last Name *",
                self.last_name_input
            ),
            (
                "Student ID",
                self.student_id_input
            ),
            (
                "University Email",
                self.email_input
            )
        ]

        # CREATE GRID LAYOUT
        grid = QGridLayout()
        grid.setHorizontalSpacing(18)
        grid.setVerticalSpacing(14)

        for index, (title, widget) in enumerate(fields):
            grid.addWidget(
                self.create_field(title, widget),
                index // 2,
                index % 2
            )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        layout.addLayout(grid)

        layout.addWidget(
            self.create_field(
                "Contact Number (Optional)",
                self.contact_input
            )
        )

        layout.addWidget(
            create_label(
                "Student ID and university email "
                "cannot be changed here.",
                "profileHelperText",
                word_wrap=True
            )
        )

        return panel

    # CREATE ACADEMIC INFORMATION
    def create_academic_information(self):
        panel, layout = self.create_section(
            "Academic Information"
        )

        # CREATE DROPDOWN MENU
        self.program_input = QComboBox()

        self.program_input.addItems(PROGRAMS)

        self.program_input.setPlaceholderText(
            "Select academic program"
        )

        # CREATE DROPDOWN MENU
        self.year_input = QComboBox()

        self.year_input.addItems(YEAR_LEVELS)

        self.year_input.setPlaceholderText(
            "Select year level"
        )

        layout.addWidget(
            self.create_field(
                "Academic Program *",
                self.program_input
            )
        )

        layout.addWidget(
            self.create_field(
                "Year Level *",
                self.year_input
            )
        )

        return panel

    # CREATE PROFESSIONAL INFORMATION
    def create_professional_information(self):
        panel, layout = self.create_section(
            "Professional Information"
        )

        # CREATE TEXT AREA
        self.skills_input = QTextEdit()

        self.skills_input.setAcceptRichText(False)

        self.skills_input.setFixedHeight(95)

        self.skills_input.setPlaceholderText(
            "Example: Python, Java, HTML, CSS, SQLite"
        )

        layout.addWidget(
            self.create_field(
                "Technical Skills (Optional)",
                self.skills_input
            )
        )

        self.skills_counter = create_label(
            "0 / 1000 characters",
            "profileCharacterCounter",
            Qt.AlignmentFlag.AlignRight
        )

        layout.addWidget(self.skills_counter)

        # CREATE TEXT AREA
        self.about_input = QTextEdit()

        self.about_input.setAcceptRichText(False)

        self.about_input.setFixedHeight(120)

        self.about_input.setPlaceholderText(
            "Write a brief introduction about yourself..."
        )

        layout.addWidget(
            self.create_field(
                "About Me (Optional)",
                self.about_input
            )
        )

        self.about_counter = create_label(
            "0 / 2000 characters",
            "profileCharacterCounter",
            Qt.AlignmentFlag.AlignRight
        )

        layout.addWidget(self.about_counter)

        # CONNECT TEXT CHANGE SIGNAL
        self.skills_input.textChanged.connect(
            self.update_character_counts
        )

        self.about_input.textChanged.connect(
            self.update_character_counts
        )

        return panel

    # UPDATE CHARACTER COUNTS
    def update_character_counts(self):
        # GET TEXT AREA INPUT
        skills_length = len(
            self.skills_input.toPlainText()
        )

        about_length = len(
            self.about_input.toPlainText()
        )

        self.skills_counter.setText(
            f"{skills_length} / 1000 characters"
        )

        self.about_counter.setText(
            f"{about_length} / 2000 characters"
        )

        for counter, over_limit in (
            (self.skills_counter, skills_length > 1000),
            (self.about_counter, about_length > 2000)
        ):
            counter.setProperty(
                "overLimit",
                over_limit
            )

            counter.style().unpolish(counter)
            counter.style().polish(counter)
            counter.update()

    # LOAD PROFILE DETAILS
    def populate_fields(self):
        self.first_name_input.setText(
            self.student["first_name"]
        )

        self.last_name_input.setText(
            self.student["last_name"]
        )

        self.student_id_input.setText(
            self.student["student_id"]
        )

        self.email_input.setText(
            self.student["email"]
        )

        self.contact_input.setText(
            self.student.get("contact_number") or ""
        )

        self.program_input.setCurrentIndex(
            self.program_input.findText(
                self.student["program"]
            )
        )

        self.year_input.setCurrentIndex(
            self.year_input.findText(
                self.student["year_level"]
            )
        )

        self.skills_input.setPlainText(
            self.student.get("technical_skills") or ""
        )

        self.about_input.setPlainText(
            self.student.get("about_me") or ""
        )

        self.student_id_input.setCursorPosition(0)

        self.email_input.setCursorPosition(0)

        self.update_character_counts()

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
                "* Required fields",
                "profileFooterLabel"
            )
        )

        layout.addStretch()

        cancel_button = create_button(
            "Cancel",
            "outlineButton",
            self.reject
        )

        cancel_button.setMinimumWidth(90)

        self.save_button = create_button(
            "Save Changes",
            "primaryButton",
            self.save_changes
        )

        self.save_button.setMinimumWidth(135)

        layout.addWidget(cancel_button)
        layout.addWidget(self.save_button)

        return footer

    # COLLECT PROFILE DETAILS
    def get_form_data(self):
        return {
            "first_name":
                self.first_name_input.text().strip(),

            "last_name":
                self.last_name_input.text().strip(),

            "program":
                self.program_input.currentText(),

            "year_level":
                self.year_input.currentText(),

            "contact_number":
                self.contact_input.text().strip(),

            "technical_skills":
                self.skills_input.toPlainText().strip(),

            "about_me":
                self.about_input.toPlainText().strip()
        }

    # VALIDATE AND SAVE PROFILE CHANGES
    def save_changes(self):
        data = self.get_form_data()

        # CHECK REQUIRED INFORMATION
        if not data["first_name"] or not data["last_name"]:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Incomplete Profile",
                "First name and last name are required."
            )

            return

        # CHECK REQUIRED INFORMATION
        if not data["program"] or not data["year_level"]:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Incomplete Profile",
                "Please select your program and year level."
            )

            return

        # CHECK INPUT LENGTH
        if len(data["technical_skills"]) > 1000:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Character Limit Exceeded",
                "Technical skills cannot exceed 1000 characters."
            )

            return

        # CHECK INPUT LENGTH
        if len(data["about_me"]) > 2000:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Character Limit Exceeded",
                "About Me cannot exceed 2000 characters."
            )

            return

        has_changes = any(
            str(self.student.get(key) or "").strip() != value
            for key, value in data.items()
        )

        if not has_changes:
            # DISPLAY INFORMATION MESSAGE
            QMessageBox.information(
                self,
                "No Changes",
                "You have not made any changes to your profile."
            )

            return

        # REQUEST USER CONFIRMATION
        confirmation = QMessageBox.question(
            self,
            "Confirm Profile Update",
            "Are you sure you want to save these changes?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        # CHECK USER CONFIRMATION
        if confirmation != QMessageBox.StandardButton.Yes:
            return

        # DISABLE COMPONENT
        self.save_button.setEnabled(False)

        # UPDATE STUDENT PROFILE
        success, message = update_student_profile(
            student_id=self.student["id"],
            **data
        )

        if success:
            self.updated_student = {
                **self.student,
                **data
            }

            # DISPLAY INFORMATION MESSAGE
            QMessageBox.information(
                self,
                "Profile Updated",
                message
            )

            # ACCEPT DIALOG
            self.accept()

        else:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Unable to Update Profile",
                message
            )

            # ENABLE COMPONENT
            self.save_button.setEnabled(True)