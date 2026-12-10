from ui_theme import apply_stylesheets

import sqlite3
import re

from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QComboBox,
    QTextEdit,
    QDateEdit,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QScrollArea,
    QDialog,
    QMessageBox
)

from database import (
    get_connection,
    create_application
)

from ui_theme import (
    LOGO_PATH,
    create_label,
    create_button,
    create_separator,
    set_window_icon
)


# APPLICATION FORM CLASS
class ApplicationForm(QDialog):
    # INITIALIZE COMPONENT
    def __init__(
        self,
        internship,
        company_logo=None,
        parent=None
    ):
        super().__init__(parent)

        self.internship = internship

        self.student = None

        self.setObjectName(
            "applicationForm"
        )

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Internship Application"
        )

        self.resize(870, 760)

        # SET MINIMUM WINDOW SIZE
        self.setMinimumSize(680, 520)

        set_window_icon(self)

        # CREATE VERTICAL LAYOUT
        main_layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        main_layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        main_layout.setSpacing(0)

        main_layout.addWidget(
            self.create_header()
        )

        # CREATE SCROLL AREA
        self.scroll_area = QScrollArea()

        self.scroll_area.setObjectName(
            "applicationScroll"
        )

        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()

        content.setObjectName(
            "applicationContent"
        )

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(content)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            26, 22, 26, 22
        )

        # SET LAYOUT SPACING
        layout.setSpacing(18)

        layout.addWidget(
            self.create_internship_information(
                company_logo
            )
        )

        layout.addWidget(
            self.create_student_information()
        )

        layout.addWidget(
            self.create_application_information()
        )

        layout.addWidget(
            self.create_documents_section()
        )

        layout.addWidget(
            self.create_notice()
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
            "application_form.qss"
        )

        self.load_student_information()

        self.save_button.setEnabled(
            self.student is not None
        )

    # GET CURRENT STUDENT ACCOUNT
    def get_current_student_id(self):
        widget = self.parentWidget()

        while widget is not None:
            for attribute in (
                "student",
                "current_student"
            ):
                student = getattr(
                    widget,
                    attribute,
                    None
                )

                if isinstance(student, dict):
                    if student.get("id") is not None:
                        return student["id"]

            widget = widget.parentWidget()

        return None

    # LOAD STUDENT INFORMATION
    def load_student_information(self):
        student_id = (
            self.get_current_student_id()
        )

        if student_id is None:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Student Session Error",
                "Unable to identify the logged-in student. "
                "Please log in again."
            )

            return

        connection = None

        # HANDLE POSSIBLE ERRORS
        try:
            # CONNECT TO DATABASE
            connection = get_connection()

            # EXECUTE DATABASE QUERY
            cursor = connection.execute("""
                SELECT
                    id,
                    first_name,
                    last_name,
                    student_id,
                    email,
                    program,
                    year_level,
                    contact_number,
                    technical_skills
                FROM students
                WHERE id = ?
            """, (student_id,))

            # RETRIEVE SINGLE RECORD
            student = cursor.fetchone()

            if student is None:
                # DISPLAY WARNING MESSAGE
                QMessageBox.warning(
                    self,
                    "Student Not Found",
                    "The registered student account could not be found."
                )

                return

            self.student = dict(student)

            self.populate_student_fields()

        # HANDLE EXCEPTION
        except sqlite3.Error:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Database Error",
                "Unable to retrieve student information."
            )

        finally:
            if connection is not None:
                # CLOSE DATABASE CONNECTION
                connection.close()

    # POPULATE STUDENT FIELDS
    def populate_student_fields(self):
        full_name = (
            f'{self.student["first_name"]} '
            f'{self.student["last_name"]}'
        )

        fields = [
            (
                self.full_name_input,
                full_name
            ),
            (
                self.student_id_input,
                self.student["student_id"]
            ),
            (
                self.email_input,
                self.student["email"]
            ),
            (
                self.program_input,
                self.student["program"]
            ),
            (
                self.year_level_input,
                self.student["year_level"]
            )
        ]

        for field, value in fields:
            field.setText(str(value))
            field.setToolTip(str(value))
            field.setCursorPosition(0)

        self.contact_input.setText(
            self.student["contact_number"] or ""
        )

        self.skills_input.setPlainText(
            self.student["technical_skills"] or ""
        )

    # CREATE HEADER
    def create_header(self):
        header = QFrame()

        header.setObjectName(
            "applicationHeader"
        )

        header.setFixedHeight(68)

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(header)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            24, 6, 24, 6
        )

        # SET LAYOUT SPACING
        layout.setSpacing(9)

        logo = QLabel()

        logo.setFixedSize(43, 43)

        logo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # LOAD IMAGE
        pixmap = QPixmap(str(LOGO_PATH))

        if not pixmap.isNull():
            logo.setPixmap(
                pixmap.scaled(
                    43,
                    43,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        brand = QLabel(
            'Intern<span style="color: #D8A900;">'
            'Track</span>'
        )

        brand.setObjectName(
            "applicationBrand"
        )

        label = create_label(
            "INTERNSHIP APPLICATION",
            "applicationHeaderLabel"
        )

        layout.addWidget(logo)
        layout.addWidget(brand)
        layout.addStretch()
        layout.addWidget(label)

        return header

    # CREATE INTERNSHIP INFORMATION
    def create_internship_information(
        self,
        company_logo
    ):
        panel = QFrame()

        panel.setObjectName(
            "selectedInternship"
        )

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(panel)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            18, 18, 18, 18
        )

        # SET LAYOUT SPACING
        layout.setSpacing(16)

        if company_logo is not None:
            layout.addWidget(company_logo)

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()

        # SET LAYOUT SPACING
        information.setSpacing(5)

        information.addWidget(
            create_label(
                "APPLYING FOR",
                "applicationEyebrow"
            )
        )

        information.addWidget(
            create_label(
                self.internship["position"],
                "selectedPosition",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                f'{self.internship["company"]} · '
                f'{self.internship["location"]}',
                "selectedCompany",
                word_wrap=True
            )
        )

        layout.addLayout(information, 1)

        return panel

    # BUILD APPLICATION FORM SECTION
    def create_section(
        self,
        title,
        subtitle
    ):
        panel = QFrame()

        panel.setObjectName(
            "applicationSection"
        )

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(panel)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            20, 18, 20, 18
        )

        # SET LAYOUT SPACING
        layout.setSpacing(12)


        layout.addWidget(
            create_label(
                title,
                "applicationSectionTitle"
            )
        )

        layout.addWidget(
            create_label(
                subtitle,
                "applicationSectionDescription",
                word_wrap=True
            )
        )

        layout.addWidget(
            create_separator()
        )

        return panel, layout

    # CREATE FIELD
    def create_field(self, name, widget):
        container = QWidget()

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(container)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        layout.setSpacing(6)

        label = create_label(
            name,
            "applicationFieldLabel"
        )

        label.setBuddy(widget)

        layout.addWidget(label)
        layout.addWidget(widget)

        return container

    # CREATE READONLY INPUT
    def create_readonly_input(self, placeholder):
        # CREATE INPUT FIELD
        field = QLineEdit()

        field.setPlaceholderText(placeholder)

        # PREVENT FIELD EDITING
        field.setReadOnly(True)

        field.setObjectName(
            "readonlyField"
        )

        return field

    # CREATE STUDENT INFORMATION
    def create_student_information(self):
        panel, layout = self.create_section(
            "Student Information",
            "Personal and academic details from your registered account."
        )

        self.full_name_input = (
            self.create_readonly_input(
                "Full name"
            )
        )

        self.student_id_input = (
            self.create_readonly_input(
                "Student ID"
            )
        )

        self.email_input = (
            self.create_readonly_input(
                "University email"
            )
        )

        self.program_input = (
            self.create_readonly_input(
                "Academic program"
            )
        )

        self.year_level_input = (
            self.create_readonly_input(
                "Year level"
            )
        )

        # CREATE INPUT FIELD
        self.contact_input = QLineEdit()

        self.contact_input.setPlaceholderText(
            "09XXXXXXXXX"
        )

        self.contact_input.setMaxLength(25)

        fields = [
            (
                "Full Name",
                self.full_name_input
            ),
            (
                "Student ID",
                self.student_id_input
            ),
            (
                "University Email",
                self.email_input
            ),
            (
                "Academic Program",
                self.program_input
            ),
            (
                "Year Level",
                self.year_level_input
            ),
            (
                "Contact Number (Optional)",
                self.contact_input
            )
        ]

        # CREATE GRID LAYOUT
        grid = QGridLayout()

        grid.setHorizontalSpacing(16)
        grid.setVerticalSpacing(12)

        for index, (name, widget) in enumerate(fields):
            grid.addWidget(
                self.create_field(
                    name, widget
                ),
                index // 2,
                index % 2
            )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        layout.addLayout(grid)

        return panel

    # CREATE APPLICATION INFORMATION
    def create_application_information(self):
        panel, layout = self.create_section(
            "Application Information",
            "Record the relevant details of your internship application."
        )

        # CREATE DATE INPUT
        self.application_date_input = QDateEdit()

        self.application_date_input.setCalendarPopup(
            True
        )

        self.application_date_input.setDate(
            QDate.currentDate()
        )

        self.application_date_input.setMaximumDate(
            QDate.currentDate()
        )

        self.application_date_input.setDisplayFormat(
            "MMMM dd, yyyy"
        )

        # CREATE DROPDOWN MENU
        self.arrangement_input = QComboBox()

        self.arrangement_input.addItems([
            "On-site",
            "Hybrid",
            "Remote"
        ])

        self.arrangement_input.setPlaceholderText(
            "Select work arrangement"
        )

        self.arrangement_input.setCurrentIndex(-1)

        # CREATE GRID LAYOUT
        grid = QGridLayout()

        grid.setHorizontalSpacing(16)

        grid.addWidget(
            self.create_field(
                "Application Date",
                self.application_date_input
            ),
            0, 0
        )

        grid.addWidget(
            self.create_field(
                "Preferred Work Arrangement *",
                self.arrangement_input
            ),
            0, 1
        )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        layout.addLayout(grid)

        # CREATE TEXT AREA
        self.skills_input = QTextEdit()

        self.skills_input.setAcceptRichText(False)

        self.skills_input.setFixedHeight(82)

        self.skills_input.setPlaceholderText(
            "Example: Python, Java, HTML, CSS, SQLite"
        )

        layout.addWidget(
            self.create_field(
                "Technical Skills (Optional)",
                self.skills_input
            )
        )

        # CREATE TEXT AREA
        self.notes_input = QTextEdit()

        self.notes_input.setAcceptRichText(False)

        self.notes_input.setFixedHeight(82)

        self.notes_input.setPlaceholderText(
            "Enter additional information..."
        )

        layout.addWidget(
            self.create_field(
                "Additional Notes (Optional)",
                self.notes_input
            )
        )

        return panel

    # CREATE DOCUMENT ROW
    def create_document_row(
        self,
        title,
        description
    ):
        panel = QFrame()

        panel.setObjectName(
            "documentRow"
        )

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(panel)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            12, 10, 12, 10
        )

        # SET LAYOUT SPACING
        layout.setSpacing(12)

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()

        information.setSpacing(4)

        information.addWidget(
            create_label(
                title,
                "documentTitle"
            )
        )

        information.addWidget(
            create_label(
                description,
                "documentDescription",
                word_wrap=True
            )
        )

        filename = create_label(
            "No file selected",
            "documentFilename"
        )

        information.addWidget(filename)

        browse_button = create_button(
            "Browse Files",
            "outlineButton"
        )

        # DISABLE COMPONENT
        browse_button.setEnabled(False)

        browse_button.setToolTip(
            "Document attachments will be available in a future update."
        )

        layout.addLayout(information, 1)

        layout.addWidget(browse_button)

        return panel, filename, browse_button

    # CREATE DOCUMENTS SECTION
    def create_documents_section(self):
        panel, layout = self.create_section(
            "Supporting Documents",
            "Optional attachments. This feature will be available in a future update."
        )

        (
            resume,
            self.resume_filename,
            self.resume_button
        ) = self.create_document_row(
            "Resume / Curriculum Vitae",
            "Academic background, experience, and technical skills."
        )

        (
            letter,
            self.letter_filename,
            self.letter_button
        ) = self.create_document_row(
            "Application Letter",
            "A formal expression of interest in the internship."
        )

        (
            other,
            self.other_filename,
            self.other_button
        ) = self.create_document_row(
            "Other Supporting Documents",
            "Certificates, endorsements, and other requirements."
        )

        layout.addWidget(resume)
        layout.addWidget(letter)
        layout.addWidget(other)

        return panel

    # CREATE NOTICE
    def create_notice(self):
        return create_label(
            "Applications are recorded locally in InternTrack "
            "for tracking purposes. They are not submitted "
            "directly to the company.",
            "applicationNotice",
            word_wrap=True
        )

    # CREATE FOOTER
    def create_footer(self):
        footer = QFrame()

        footer.setObjectName(
            "applicationFooter"
        )

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(footer)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            26, 12, 26, 12
        )

        # SET LAYOUT SPACING
        layout.setSpacing(10)

        layout.addWidget(
            create_label(
                "* Required fields",
                "applicationFooterLabel"
            )
        )

        layout.addStretch()

        cancel_button = create_button(
            "Cancel",
            "outlineButton",
            self.reject
        )

        cancel_button.setMinimumWidth(100)

        self.save_button = create_button(
            "Save Application",
            "primaryButton",
            self.save_application
        )

        self.save_button.setMinimumWidth(150)

        # DISABLE COMPONENT
        self.save_button.setEnabled(False)

        layout.addWidget(cancel_button)

        layout.addWidget(
            self.save_button
        )

        return footer

    # VALIDATE APPLICATION
    def validate_application(self):
        if self.student is None:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Student Session Error",
                "Please log in again before saving an application."
            )

            return False

        if self.arrangement_input.currentIndex() == -1:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Incomplete Application",
                "Please select your preferred work arrangement."
            )

            self.arrangement_input.setFocus()

            self.scroll_area.ensureWidgetVisible(
                self.arrangement_input
            )

            return False

        # GET USER INPUT
        contact = (
            self.contact_input.text().strip()
        )

        if contact:
            normalized = re.sub(
                r"[\s()-]",
                "",
                contact
            )

            if not re.fullmatch(
                r"\+?[0-9]{7,15}",
                normalized
            ):
                # DISPLAY WARNING MESSAGE
                QMessageBox.warning(
                    self,
                    "Invalid Contact Number",
                    "Please enter a valid contact number."
                )

                self.contact_input.setFocus()

                self.scroll_area.ensureWidgetVisible(
                    self.contact_input
                )

                return False

        if self.application_date_input.date() > QDate.currentDate():
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Invalid Application Date",
                "Application date cannot be in the future."
            )

            return False

        return True

    # VALIDATE AND SAVE APPLICATION
    def save_application(self):
        if not self.validate_application():
            return

        company = self.internship["company"]

        position = self.internship["position"]

        location = self.internship["location"]

        application_date = (
            self.application_date_input.date().toString(
                "yyyy-MM-dd"
            )
        )

        # GET USER INPUT
        contact_number = (
            self.contact_input.text().strip()
        )

        # GET SELECTED OPTION
        arrangement = (
            self.arrangement_input.currentText()
        )

        # GET TEXT AREA INPUT
        technical_skills = (
            self.skills_input.toPlainText().strip()
        )

        notes = (
            self.notes_input.toPlainText().strip()
        )

        # REQUEST USER CONFIRMATION
        confirmation = QMessageBox.question(
            self,
            "Confirm Application",
            f"Save your application record for\n\n"
            f"{position}\n"
            f"at {company}?\n\n"
            f"This application will be recorded locally.",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        # CHECK USER CONFIRMATION
        if confirmation != QMessageBox.StandardButton.Yes:
            return

        # DISABLE COMPONENT
        self.save_button.setEnabled(False)

        # SAVE APPLICATION RECORD
        success, message = create_application(
            student_id=self.student["id"],
            internship_id=self.internship["id"],
            company=company,
            position=position,
            location=location,
            application_date=application_date,
            contact_number=contact_number,
            arrangement=arrangement,
            technical_skills=technical_skills,
            notes=notes
        )

        if success:
            # DISPLAY INFORMATION MESSAGE
            QMessageBox.information(
                self,
                "Application Saved",
                f"{message}\n\n"
                f"Company: {company}\n"
                f"Position: {position}\n"
                f"Status: Pending"
            )

            # ACCEPT DIALOG
            self.accept()

        else:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Unable to Save Application",
                message
            )

            # ENABLE COMPONENT
            self.save_button.setEnabled(True)