from ui_theme import apply_stylesheets

from PyQt6.QtCore import Qt, QDate

from PyQt6.QtWidgets import (
    QWidget,
    QDialog,
    QFrame,
    QLineEdit,
    QComboBox,
    QDateEdit,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QScrollArea,
    QMessageBox
)

from application_updates import update_application

from internships_page import create_company_logo

from ui_theme import (
    create_label,
    create_button,
    create_separator,
    set_window_icon
)


# EDIT APPLICATION DIALOG CLASS
class EditApplicationDialog(QDialog):
    # INITIALIZE COMPONENT
    def __init__(
        self,
        application,
        student,
        parent=None
    ):
        super().__init__(parent)

        self.application = application
        self.student = student

        self.setObjectName(
            "editApplicationDialog"
        )

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Edit Application"
        )

        self.resize(720, 690)
        # SET MINIMUM WINDOW SIZE
        self.setMinimumSize(550, 480)

        set_window_icon(self)

        # CREATE VERTICAL LAYOUT
        main_layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        main_layout.setContentsMargins(
            26, 24, 26, 20
        )

        # SET LAYOUT SPACING
        main_layout.setSpacing(18)

        main_layout.addLayout(
            self.create_header()
        )

        main_layout.addWidget(
            create_separator()
        )

        # CREATE SCROLL AREA
        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(
            True
        )

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()

        content.setObjectName(
            "editApplicationContent"
        )

        # CREATE VERTICAL LAYOUT
        content_layout = QVBoxLayout(content)

        # SET LAYOUT MARGINS
        content_layout.setContentsMargins(
            0, 0, 6, 0
        )

        # SET LAYOUT SPACING
        content_layout.setSpacing(16)

        content_layout.addWidget(
            self.create_information_panel()
        )

        content_layout.addWidget(
            create_label(
                "Company, position, location, and application "
                "status will remain unchanged.",
                "detailsNotice",
                word_wrap=True
            )
        )

        content_layout.addStretch()

        self.scroll_area.setWidget(content)

        main_layout.addWidget(
            self.scroll_area, 1
        )

        main_layout.addWidget(
            create_separator()
        )

        main_layout.addLayout(
            self.create_footer()
        )

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "applications.qss"
        )

        self.populate_fields()

    # CREATE HEADER
    def create_header(self):
        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout()

        # SET LAYOUT SPACING
        layout.setSpacing(16)

        logo = create_company_logo(
            self.application["company"],
            72
        )

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()

        # SET LAYOUT SPACING
        information.setSpacing(5)

        information.addWidget(
            create_label(
                f'EDIT APPLICATION / '
                f'APP-{self.application["id"]:04d}',
                "detailsEyebrow"
            )
        )

        information.addWidget(
            create_label(
                self.application["company"],
                "detailsCompany",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                self.application["position"],
                "detailsPosition",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                self.application["location"],
                "detailsPosition",
                word_wrap=True
            )
        )

        layout.addWidget(logo)

        layout.addLayout(information, 1)

        return layout

    # CREATE FIELD
    def create_field(self, title, widget):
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
            title,
            "editFieldLabel"
        )

        label.setBuddy(widget)

        layout.addWidget(label)

        layout.addWidget(widget)

        return container

    # CREATE INFORMATION PANEL
    def create_information_panel(self):
        panel = QFrame()

        panel.setObjectName(
            "editApplicationPanel"
        )

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(panel)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            20, 18, 20, 18
        )

        # SET LAYOUT SPACING
        layout.setSpacing(15)

        layout.addWidget(
            create_label(
                "Application Information",
                "detailsSectionTitle"
            )
        )

        layout.addWidget(
            create_label(
                "Update the information recorded "
                "for this internship application.",
                "applicationRecordsDescription",
                word_wrap=True
            )
        )

        layout.addWidget(
            create_separator()
        )

        # CREATE DATE INPUT
        self.application_date_input = QDateEdit()

        self.application_date_input.setCalendarPopup(
            True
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

        # CREATE GRID LAYOUT
        grid = QGridLayout()

        grid.setHorizontalSpacing(16)
        grid.setVerticalSpacing(12)

        grid.addWidget(
            self.create_field(
                "Application Date *",
                self.application_date_input
            ),
            0, 0
        )

        grid.addWidget(
            self.create_field(
                "Work Arrangement *",
                self.arrangement_input
            ),
            0, 1
        )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        layout.addLayout(grid)

        # CREATE INPUT FIELD
        self.contact_input = QLineEdit()

        self.contact_input.setPlaceholderText(
            "09XXXXXXXXX"
        )

        self.contact_input.setMaxLength(25)

        layout.addWidget(
            self.create_field(
                "Contact Number (Optional)",
                self.contact_input
            )
        )

        # CREATE TEXT AREA
        self.skills_input = QTextEdit()

        self.skills_input.setAcceptRichText(False)

        self.skills_input.setFixedHeight(85)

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

        self.notes_input.setFixedHeight(95)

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

    # CREATE FOOTER
    def create_footer(self):
        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout()

        # SET LAYOUT SPACING
        layout.setSpacing(10)

        layout.addWidget(
            create_label(
                "* Required fields",
                "recordsCaption"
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
            "Save Changes",
            "primaryButton",
            self.save_changes
        )

        self.save_button.setMinimumWidth(135)

        layout.addWidget(cancel_button)

        layout.addWidget(self.save_button)

        return layout

    # LOAD APPLICATION DETAILS
    def populate_fields(self):
        saved_date = QDate.fromString(
            self.application["application_date"],
            "yyyy-MM-dd"
        )

        if not saved_date.isValid():
            saved_date = QDate.currentDate()

        self.application_date_input.setDate(
            saved_date
        )

        arrangement_index = (
            self.arrangement_input.findText(
                self.application["arrangement"]
            )
        )

        self.arrangement_input.setCurrentIndex(
            arrangement_index
        )

        self.contact_input.setText(
            self.application["contact_number"]
            or ""
        )

        self.skills_input.setPlainText(
            self.application["technical_skills"]
            or ""
        )

        self.notes_input.setPlainText(
            self.application["notes"]
            or ""
        )

    # SAVE APPLICATION CHANGES
    def save_changes(self):
        # REQUEST USER CONFIRMATION
        confirmation = QMessageBox.question(
            self,
            "Confirm Changes",
            "Save the changes made to this application?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        # CHECK USER CONFIRMATION
        if confirmation != QMessageBox.StandardButton.Yes:
            return

        # DISABLE COMPONENT
        self.save_button.setEnabled(False)

        # UPDATE APPLICATION RECORD
        success, message = update_application(
            application_id=self.application["id"],
            student_id=self.student["id"],
            application_date=(
                self.application_date_input.date()
                .toString("yyyy-MM-dd")
            ),
            contact_number=(
                self.contact_input.text().strip()
            ),
            arrangement=(
                self.arrangement_input.currentText()
            ),
            technical_skills=(
                self.skills_input.toPlainText().strip()
            ),
            notes=(
                self.notes_input.toPlainText().strip()
            )
        )

        if success:
            # DISPLAY INFORMATION MESSAGE
            QMessageBox.information(
                self,
                "Application Updated",
                message
            )

            # ACCEPT DIALOG
            self.accept()

        else:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Unable to Update Application",
                message
            )

            # ENABLE COMPONENT
            self.save_button.setEnabled(True)