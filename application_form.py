import sqlite3
import re
from pathlib import Path

from PyQt6.QtCore import Qt, QDate
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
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


BASE_DIR = Path(__file__).resolve().parent


class ApplicationForm(QDialog):
    def __init__(self, internship, company_logo=None, parent=None):
        super().__init__(parent)

        self.internship = internship
        self.student = None

        self.setObjectName("applicationForm")

        self.setWindowTitle(
            "InternTrack | Internship Application"
        )

        self.resize(850, 780)
        self.setMinimumSize(700, 550)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        main_layout.addWidget(self.create_header())

        self.scroll_area = QScrollArea()
        self.scroll_area.setObjectName("applicationScroll")
        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()
        content.setObjectName("applicationContent")

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(28, 25, 28, 25)
        content_layout.setSpacing(20)

        content_layout.addWidget(
            self.create_internship_information(company_logo)
        )

        content_layout.addWidget(
            self.create_student_information()
        )

        content_layout.addWidget(
            self.create_application_information()
        )

        content_layout.addWidget(
            self.create_documents_section()
        )

        content_layout.addWidget(
            self.create_notice()
        )

        content_layout.addStretch()

        self.scroll_area.setWidget(content)

        main_layout.addWidget(self.scroll_area, 1)

        main_layout.addWidget(
            self.create_footer()
        )

        with open(
            BASE_DIR / "application_form.qss",
            "r",
            encoding="utf-8"
        ) as file:
            stylesheet = file.read()

        stylesheet = stylesheet.replace(
            "assets/chevron_down.svg",
            (BASE_DIR / "assets" / "chevron_down.svg").as_posix()
        )

        self.setStyleSheet(stylesheet)

        self.load_student_information()

        self.save_button.setEnabled(
            self.student is not None
        )

    def get_current_student_id(self):
        widget = self.parentWidget()

        while widget is not None:
            student = getattr(widget, "student", None)

            if isinstance(student, dict):
                if student.get("id") is not None:
                    return student["id"]

            widget = widget.parentWidget()

        return None

    def load_student_information(self):
        student_id = self.get_current_student_id()

        if student_id is None:
            QMessageBox.warning(
                self,
                "Student Session Error",
                "Unable to identify the logged-in student. "
                "Please log in again."
            )
            return

        connection = None

        try:
            connection = get_connection()

            cursor = connection.cursor()

            cursor.execute("""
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

            student = cursor.fetchone()

            if student is None:
                QMessageBox.warning(
                    self,
                    "Student Not Found",
                    "The registered student account "
                    "could not be found."
                )
                return

            self.student = dict(student)

            self.populate_student_fields()

        except sqlite3.Error:
            QMessageBox.warning(
                self,
                "Database Error",
                "Unable to retrieve student information."
            )

        finally:
            if connection is not None:
                connection.close()

    def populate_student_fields(self):
        full_name = (
            f'{self.student["first_name"]} '
            f'{self.student["last_name"]}'
        )

        self.full_name_input.setText(full_name)

        self.student_id_input.setText(
            self.student["student_id"]
        )

        self.email_input.setText(
            self.student["email"]
        )

        self.program_input.setText(
            self.student["program"]
        )

        self.year_level_input.setText(
            self.student["year_level"]
        )

        self.contact_input.setText(
            self.student["contact_number"] or ""
        )

        self.skills_input.setPlainText(
            self.student["technical_skills"] or ""
        )

        self.full_name_input.setToolTip(full_name)

        self.email_input.setToolTip(
            self.student["email"]
        )

        self.program_input.setToolTip(
            self.student["program"]
        )

        self.student_id_input.setCursorPosition(0)
        self.full_name_input.setCursorPosition(0)
        self.email_input.setCursorPosition(0)
        self.program_input.setCursorPosition(0)
        self.year_level_input.setCursorPosition(0)

        self.contact_input.setFocus()

    def create_header(self):
        header = QFrame()
        header.setObjectName("applicationHeader")
        header.setFixedHeight(65)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(25, 10, 25, 10)

        brand = QLabel(
            'Intern<span style="color: #F5C518;">Track.</span>'
        )

        brand.setObjectName("applicationBrand")

        page_label = QLabel("INTERNSHIP APPLICATION")

        page_label.setObjectName(
            "applicationHeaderLabel"
        )

        layout.addWidget(brand)
        layout.addStretch()
        layout.addWidget(page_label)

        return header

    def create_internship_information(self, company_logo):
        panel = QFrame()
        panel.setObjectName("selectedInternship")

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(18)

        if company_logo is not None:
            layout.addWidget(company_logo)

        information = QVBoxLayout()
        information.setSpacing(5)

        eyebrow = QLabel("APPLYING FOR")
        eyebrow.setObjectName("applicationEyebrow")

        position = QLabel(
            self.internship["position"]
        )

        position.setObjectName("selectedPosition")
        position.setWordWrap(True)

        company = QLabel(
            f'{self.internship["company"]} · '
            f'{self.internship["location"]}'
        )

        company.setObjectName("selectedCompany")
        company.setWordWrap(True)

        information.addWidget(eyebrow)
        information.addWidget(position)
        information.addWidget(company)

        layout.addLayout(information, 1)

        return panel

    def create_section(self, title, subtitle):
        panel = QFrame()
        panel.setObjectName("applicationSection")

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(22, 20, 22, 22)
        layout.setSpacing(15)

        heading = QLabel(title)
        heading.setObjectName("applicationSectionTitle")

        description = QLabel(subtitle)

        description.setObjectName(
            "applicationSectionDescription"
        )

        description.setWordWrap(True)

        layout.addWidget(heading)
        layout.addWidget(description)

        separator = QFrame()
        separator.setObjectName("applicationSeparator")
        separator.setFixedHeight(1)

        layout.addWidget(separator)

        return panel, layout

    def create_field(self, label_text, widget):
        container = QWidget()

        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(7)

        label = QLabel(label_text)
        label.setObjectName("applicationFieldLabel")
        label.setBuddy(widget)

        layout.addWidget(label)
        layout.addWidget(widget)

        return container

    def create_readonly_input(self, placeholder):
        field = QLineEdit()

        field.setPlaceholderText(placeholder)
        field.setReadOnly(True)
        field.setObjectName("readonlyField")

        field.setCursor(
            Qt.CursorShape.ArrowCursor
        )

        return field

    def create_student_information(self):
        panel, layout = self.create_section(
            "Student Information",
            "Your personal and academic information is "
            "automatically retrieved from your registered account."
        )

        self.full_name_input = self.create_readonly_input(
            "Full name"
        )

        self.student_id_input = self.create_readonly_input(
            "Student ID"
        )

        self.email_input = self.create_readonly_input(
            "University email"
        )

        self.program_input = self.create_readonly_input(
            "Academic program"
        )

        self.year_level_input = self.create_readonly_input(
            "Year level"
        )

        self.contact_input = QLineEdit()

        self.contact_input.setPlaceholderText(
            "09XXXXXXXXX"
        )

        self.contact_input.setMaxLength(25)

        grid = QGridLayout()
        grid.setHorizontalSpacing(18)
        grid.setVerticalSpacing(15)

        grid.addWidget(
            self.create_field(
                "Full Name",
                self.full_name_input
            ),
            0, 0
        )

        grid.addWidget(
            self.create_field(
                "Student ID",
                self.student_id_input
            ),
            0, 1
        )

        grid.addWidget(
            self.create_field(
                "University Email",
                self.email_input
            ),
            1, 0
        )

        grid.addWidget(
            self.create_field(
                "Academic Program",
                self.program_input
            ),
            1, 1
        )

        grid.addWidget(
            self.create_field(
                "Year Level",
                self.year_level_input
            ),
            2, 0
        )

        grid.addWidget(
            self.create_field(
                "Contact Number (Optional)",
                self.contact_input
            ),
            2, 1
        )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        layout.addLayout(grid)

        return panel

    def create_application_information(self):
        panel, layout = self.create_section(
            "Application Information",
            "Provide relevant details about your internship application."
        )

        self.application_date_input = QDateEdit()

        self.application_date_input.setCalendarPopup(True)

        self.application_date_input.setDate(
            QDate.currentDate()
        )

        self.application_date_input.setMaximumDate(
            QDate.currentDate()
        )

        self.application_date_input.setDisplayFormat(
            "MMMM dd, yyyy"
        )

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

        grid = QGridLayout()
        grid.setHorizontalSpacing(18)
        grid.setVerticalSpacing(15)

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

        self.skills_input = QTextEdit()

        self.skills_input.setPlaceholderText(
            "Example: Python, Java, HTML, CSS, SQLite"
        )

        self.skills_input.setAcceptRichText(False)
        self.skills_input.setFixedHeight(95)

        layout.addWidget(
            self.create_field(
                "Technical Skills (Optional)",
                self.skills_input
            )
        )

        self.notes_input = QTextEdit()

        self.notes_input.setPlaceholderText(
            "Enter additional information about "
            "your internship application..."
        )

        self.notes_input.setAcceptRichText(False)
        self.notes_input.setFixedHeight(95)

        layout.addWidget(
            self.create_field(
                "Additional Notes (Optional)",
                self.notes_input
            )
        )

        return panel

    def create_document_row(self, title, description):
        panel = QFrame()
        panel.setObjectName("documentRow")

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(15, 12, 15, 12)
        layout.setSpacing(12)

        icon = QLabel("▤")
        icon.setObjectName("documentIcon")
        icon.setFixedSize(42, 42)

        icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        information = QVBoxLayout()
        information.setSpacing(4)

        document_title = QLabel(title)
        document_title.setObjectName("documentTitle")

        document_description = QLabel(description)

        document_description.setObjectName(
            "documentDescription"
        )

        document_description.setWordWrap(True)

        file_name = QLabel("No file selected")
        file_name.setObjectName("documentFilename")

        browse_button = QPushButton("Browse Files")

        browse_button.setObjectName(
            "documentBrowseButton"
        )

        browse_button.setEnabled(False)

        browse_button.setToolTip(
            "Document attachments will be available "
            "in a future update."
        )

        information.addWidget(document_title)
        information.addWidget(document_description)
        information.addWidget(file_name)

        layout.addWidget(icon)
        layout.addLayout(information, 1)
        layout.addWidget(browse_button)

        return panel, file_name, browse_button

    def create_documents_section(self):
        panel, layout = self.create_section(
            "Supporting Documents",
            "Document attachments will be available "
            "in a future update."
        )

        (
            resume_row,
            self.resume_filename,
            self.resume_button
        ) = self.create_document_row(
            "Resume / Curriculum Vitae",
            "Your academic background, experience, and skills."
        )

        (
            letter_row,
            self.letter_filename,
            self.letter_button
        ) = self.create_document_row(
            "Application Letter",
            "Your formal letter expressing interest in the internship."
        )

        (
            other_row,
            self.other_filename,
            self.other_button
        ) = self.create_document_row(
            "Other Supporting Documents",
            "Certificates, endorsements, or additional requirements."
        )

        layout.addWidget(resume_row)
        layout.addWidget(letter_row)
        layout.addWidget(other_row)

        optional = QLabel(
            "You can save your application without attachments."
        )

        optional.setObjectName("optionalDocumentLabel")

        layout.addWidget(optional)

        return panel

    def create_notice(self):
        panel = QFrame()
        panel.setObjectName("applicationNotice")

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(15, 12, 15, 12)
        layout.setSpacing(10)

        icon = QLabel("ⓘ")
        icon.setObjectName("noticeIcon")

        notice = QLabel(
            "Applications are recorded locally in InternTrack "
            "for tracking purposes. They are not submitted "
            "directly to the company."
        )

        notice.setObjectName("noticeText")
        notice.setWordWrap(True)

        layout.addWidget(icon)
        layout.addWidget(notice, 1)

        return panel

    def create_footer(self):
        footer = QFrame()
        footer.setObjectName("applicationFooter")

        layout = QHBoxLayout(footer)
        layout.setContentsMargins(28, 14, 28, 14)
        layout.setSpacing(12)

        status = QLabel("* Required fields")

        status.setObjectName("applicationFooterLabel")

        cancel_button = QPushButton("Cancel")

        cancel_button.setObjectName(
            "applicationSecondaryButton"
        )

        cancel_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        cancel_button.clicked.connect(self.reject)

        self.save_button = QPushButton("Save Application")

        self.save_button.setObjectName(
            "applicationPrimaryButton"
        )

        self.save_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.save_button.setEnabled(False)

        self.save_button.clicked.connect(
            self.save_application
        )

        layout.addWidget(status)
        layout.addStretch()
        layout.addWidget(cancel_button)
        layout.addWidget(self.save_button)

        return footer

    def validate_application(self):
        if self.student is None:
            QMessageBox.warning(
                self,
                "Student Session Error",
                "Please log in again before saving an application."
            )

            return False

        if self.arrangement_input.currentIndex() == -1:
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

        contact_number = self.contact_input.text().strip()

        if contact_number:
            normalized_number = re.sub(
                r"[\s()-]",
                "",
                contact_number
            )

            if not re.fullmatch(
                r"\+?[0-9]{7,15}",
                normalized_number
            ):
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
            QMessageBox.warning(
                self,
                "Invalid Application Date",
                "Application date cannot be in the future."
            )

            return False

        return True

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

        contact_number = self.contact_input.text().strip()

        arrangement = self.arrangement_input.currentText()

        technical_skills = (
            self.skills_input.toPlainText().strip()
        )

        notes = self.notes_input.toPlainText().strip()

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

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        self.save_button.setEnabled(False)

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
            QMessageBox.information(
                self,
                "Application Saved",
                f"{message}\n\n"
                f"Company: {company}\n"
                f"Position: {position}\n"
                f"Status: Pending"
            )

            self.accept()

        else:
            QMessageBox.warning(
                self,
                "Unable to Save Application",
                message
            )

            self.save_button.setEnabled(True)