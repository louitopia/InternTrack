from ui_theme import apply_stylesheets

from datetime import date
import sqlite3

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget,
    QLineEdit,
    QComboBox,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QScrollArea,
    QDialog,
    QTableWidget,
    QHeaderView,
    QAbstractItemView,
    QMessageBox
)

from database import get_connection
from internships_page import create_company_logo
from edit_application import EditApplicationDialog
from application_updates import delete_application

from ui_theme import (
    CampusBackground,
    PageHeading,
    STATUS_COLORS,
    create_label,
    create_button,
    create_separator,
    create_status_label,
    set_window_icon
)


# FORMAT APPLICATION DATE
def format_date(value):
    try:
        return date.fromisoformat(value).strftime(
            "%b %d, %Y"
        )

    # HANDLE EXCEPTION
    except (ValueError, TypeError):
        return str(value or "")


# RETRIEVE STUDENT APPLICATIONS
def get_student_applications(student_id):
    # CONNECT TO DATABASE
    connection = get_connection()

    try:
        # EXECUTE DATABASE QUERY
        cursor = connection.execute("""
            SELECT *
            FROM applications
            WHERE student_id = ?
            ORDER BY application_date DESC, id DESC
        """, (student_id,))

        return [
            dict(row)
            for row in cursor.fetchall()
        ]

    finally:
        # CLOSE DATABASE CONNECTION
        connection.close()


# APPLICATION DETAILS DIALOG CLASS
class ApplicationDetailsDialog(QDialog):
    def __init__(self, application, parent=None):
        super().__init__(parent)

        self.application = application

        self.setObjectName("applicationDetailsDialog")

        self.setWindowTitle(
            "InternTrack | Application Details"
        )

        self.resize(650, 620)
        self.setMinimumSize(520, 450)

        set_window_icon(self)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(26, 24, 26, 20)
        main_layout.setSpacing(18)

        header = QHBoxLayout()
        header.setSpacing(16)

        logo = create_company_logo(
            application["company"], 72
        )

        information = QVBoxLayout()
        information.setSpacing(5)

        information.addWidget(
            create_label(
                f'APPLICATION / APP-{application["id"]:04d}',
                "detailsEyebrow"
            )
        )

        information.addWidget(
            create_label(
                application["company"],
                "detailsCompany",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                application["position"],
                "detailsPosition",
                word_wrap=True
            )
        )

        header.addWidget(logo)
        header.addLayout(information, 1)

        main_layout.addLayout(header)
        main_layout.addWidget(create_separator())

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()

        content.setObjectName(
            "applicationDetailsContent"
        )

        layout = QVBoxLayout(content)
        layout.setContentsMargins(0, 0, 6, 0)
        layout.setSpacing(16)

        status_panel = QFrame()

        status_panel.setObjectName(
            "detailsStatusPanel"
        )

        status_layout = QHBoxLayout(status_panel)

        status_layout.setContentsMargins(
            14, 12, 14, 12
        )

        status_layout.addWidget(
            create_label(
                "Application Status",
                "detailsSectionTitle"
            )
        )

        status_layout.addStretch()

        status_layout.addWidget(
            create_status_label(
                application["status"]
            )
        )

        layout.addWidget(status_panel)

        layout.addWidget(
            create_label(
                "Application Information",
                "detailsSectionTitle"
            )
        )

        grid = QGridLayout()
        grid.setHorizontalSpacing(20)
        grid.setVerticalSpacing(18)

        fields = [
            (
                "Application ID",
                f'APP-{application["id"]:04d}'
            ),
            (
                "Date Applied",
                format_date(application["application_date"])
            ),
            (
                "Location",
                application["location"]
            ),
            (
                "Work Arrangement",
                application["arrangement"]
            ),
            (
                "Contact Number",
                application["contact_number"] or "Not provided"
            )
        ]

        for index, (name, value) in enumerate(fields):
            grid.addWidget(
                self.create_detail_field(name, value),
                index // 2,
                index % 2
            )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        layout.addLayout(grid)
        layout.addWidget(create_separator())

        layout.addWidget(
            self.create_detail_field(
                "Technical Skills",
                application["technical_skills"]
                or "Not provided"
            )
        )

        layout.addWidget(
            self.create_detail_field(
                "Additional Notes",
                application["notes"]
                or "No additional notes"
            )
        )

        layout.addWidget(
            create_label(
                "This application is recorded locally "
                "in InternTrack. It is not submitted "
                "directly to the company.",
                "detailsNotice",
                word_wrap=True
            )
        )

        layout.addStretch()

        scroll_area.setWidget(content)

        main_layout.addWidget(scroll_area, 1)
        main_layout.addWidget(create_separator())

        footer = QHBoxLayout()
        footer.addStretch()

        close_button = create_button(
            "Close",
            "primaryButton",
            self.accept
        )

        close_button.setFixedWidth(110)

        footer.addWidget(close_button)

        main_layout.addLayout(footer)

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "applications.qss"
        )

    # CREATE DETAIL FIELD
    def create_detail_field(self, name, value):
        container = QWidget()

        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        layout.addWidget(
            create_label(name, "detailsFieldLabel")
        )

        value_label = create_label(
            value,
            "detailsFieldValue",
            word_wrap=True
        )

        value_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        layout.addWidget(value_label)

        return container


# DELETE APPLICATION DIALOG CLASS
class DeleteApplicationDialog(QDialog):
    def __init__(self, application, parent=None):
        super().__init__(parent)

        self.setObjectName("deleteApplicationDialog")

        self.setWindowTitle(
            "InternTrack | Delete Application"
        )

        self.setFixedWidth(490)

        set_window_icon(self)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(26, 24, 26, 24)
        layout.setSpacing(16)

        layout.addWidget(
            create_label(
                "REMOVE APPLICATION",
                "deleteEyebrow"
            )
        )

        layout.addWidget(
            create_label(
                "Delete Application?",
                "deleteDialogTitle"
            )
        )

        layout.addWidget(
            create_label(
                "Are you sure you want to remove "
                "the following application?",
                "deleteDialogDescription",
                word_wrap=True
            )
        )

        record_panel = QFrame()

        record_panel.setObjectName(
            "deleteRecordPanel"
        )

        record_layout = QHBoxLayout(record_panel)

        record_layout.setContentsMargins(
            14, 14, 14, 14
        )

        record_layout.setSpacing(12)

        logo = create_company_logo(
            application["company"], 52
        )

        information = QVBoxLayout()
        information.setSpacing(5)

        information.addWidget(
            create_label(
                application["company"],
                "tableCompanyName",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                application["position"],
                "deleteDialogDescription",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                f'APP-{application["id"]:04d}',
                "recordsCaption"
            )
        )

        record_layout.addWidget(logo)
        record_layout.addLayout(information, 1)

        layout.addWidget(record_panel)

        layout.addWidget(
            create_label(
                "This action permanently removes the "
                "application from InternTrack and cannot "
                "be undone. It does not withdraw an "
                "application from the company.",
                "deleteWarning",
                word_wrap=True
            )
        )

        layout.addWidget(create_separator())

        buttons = QHBoxLayout()
        buttons.setSpacing(10)
        buttons.addStretch()

        cancel_button = create_button(
            "Cancel",
            "outlineButton",
            self.reject
        )

        cancel_button.setMinimumWidth(90)

        delete_button = create_button(
            "Delete Application",
            "dangerButton",
            self.accept
        )

        delete_button.setAutoDefault(False)
        delete_button.setDefault(False)

        cancel_button.setAutoDefault(True)
        cancel_button.setDefault(True)

        buttons.addWidget(cancel_button)
        buttons.addWidget(delete_button)

        layout.addLayout(buttons)

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "applications.qss"
        )

        cancel_button.setFocus()


# APPLICATIONS PAGE CLASS
class ApplicationsPage(QWidget):
    explore_requested = pyqtSignal()

    def __init__(self, student):
        super().__init__()

        self.student = student
        self.applications = []
        self.filtered_applications = []
        self.load_failed = False

        self.setObjectName("applicationsPage")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = CampusBackground()

        layout = QVBoxLayout(content)
        layout.setContentsMargins(36, 22, 36, 12)
        layout.setSpacing(20)

        layout.addWidget(
            PageHeading(
                "INTERNSHIP MANAGEMENT",
                "My applications.",
                "Manage your internship records "
                "and monitor your progress."
            )
        )

        layout.addLayout(
            self.create_summary_cards()
        )

        layout.addWidget(
            self.create_applications_table()
        )

        layout.addStretch()


        self.scroll_area.setWidget(content)

        main_layout.addWidget(self.scroll_area)

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "applications.qss"
        )

        self.search_input.textChanged.connect(
            self.apply_filters
        )

        self.status_filter.currentTextChanged.connect(
            self.apply_filters
        )

    # CREATE SUMMARY CARD
    def create_summary_card(
        self,
        title,
        description,
        highlighted=False
    ):
        panel = QFrame()

        panel.setObjectName(
            "applicationsSummaryCard"
        )

        panel.setMinimumHeight(130)

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(6)

        layout.addWidget(
            create_label(title, "summaryCardTitle")
        )

        value = create_label(
            "00", "summaryCardValue"
        )

        layout.addWidget(value)

        layout.addWidget(
            create_label(
                description,
                "summaryCardDescription",
                word_wrap=True
            )
        )

        accent = QFrame()
        accent.setFixedHeight(3)

        accent.setObjectName(
            "summaryAccent"
            if highlighted
            else "summaryNeutralAccent"
        )

        layout.addStretch()
        layout.addWidget(accent)

        return panel, value

    # CREATE SUMMARY CARDS
    def create_summary_cards(self):
        layout = QHBoxLayout()
        layout.setSpacing(16)

        total_card, self.total_count = (
            self.create_summary_card(
                "Total Applications",
                "All recorded applications",
                True
            )
        )

        progress_card, self.progress_count = (
            self.create_summary_card(
                "In Progress",
                "Pending, review, and interviews"
            )
        )

        accepted_card, self.accepted_count = (
            self.create_summary_card(
                "Accepted",
                "Successful applications"
            )
        )

        layout.addWidget(total_card, 1)
        layout.addWidget(progress_card, 1)
        layout.addWidget(accepted_card, 1)

        return layout

    # CREATE FILTER PANEL
    def create_filter_panel(self):
        panel = QFrame()

        panel.setObjectName(
            "applicationFilterPanel"
        )

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        search_container = QWidget()

        search_layout = QVBoxLayout(
            search_container
        )

        search_layout.setContentsMargins(0, 0, 0, 0)
        search_layout.setSpacing(6)

        search_label = create_label(
            "Search applications",
            "filterFieldLabel"
        )

        self.search_input = QLineEdit()

        self.search_input.setObjectName(
            "applicationSearchInput"
        )

        self.search_input.setPlaceholderText(
            "Search by company, position, or location..."
        )

        self.search_input.setClearButtonEnabled(True)
        self.search_input.setMinimumHeight(40)

        search_label.setBuddy(self.search_input)

        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_input)

        status_container = QWidget()

        status_layout = QVBoxLayout(
            status_container
        )

        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(6)

        status_label = create_label(
            "Application status",
            "filterFieldLabel"
        )

        self.status_filter = QComboBox()

        self.status_filter.setObjectName(
            "applicationStatusFilter"
        )

        self.status_filter.addItem("All statuses")

        self.status_filter.addItems(
            list(STATUS_COLORS.keys())
        )

        self.status_filter.setFixedWidth(200)
        self.status_filter.setMinimumHeight(40)

        status_label.setBuddy(self.status_filter)

        status_layout.addWidget(status_label)
        status_layout.addWidget(self.status_filter)

        self.clear_filters_button = create_button(
            "Clear Filters",
            "outlineButton",
            self.clear_filters
        )

        self.clear_filters_button.setMinimumHeight(40)
        self.clear_filters_button.setMinimumWidth(110)
        self.clear_filters_button.setEnabled(False)

        layout.addWidget(search_container, 1)
        layout.addWidget(status_container)

        layout.addWidget(
            self.clear_filters_button,
            alignment=Qt.AlignmentFlag.AlignBottom
        )

        return panel

    # CREATE APPLICATIONS TABLE
    def create_applications_table(self):
        panel = QFrame()

        panel.setObjectName(
            "applicationRecordsPanel"
        )

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(22, 20, 22, 18)
        layout.setSpacing(15)

        header = QHBoxLayout()

        information = QVBoxLayout()
        information.setSpacing(5)

        information.addWidget(
            create_label(
                "Application Records",
                "applicationRecordsTitle"
            )
        )

        information.addWidget(
            create_label(
                "All internship applications recorded "
                "under your student account.",
                "applicationRecordsDescription",
                word_wrap=True
            )
        )

        header.addLayout(information, 1)

        self.records_count = create_label(
            "0 applications",
            "applicationRecordsCount"
        )

        header.addWidget(
            self.records_count,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        layout.addLayout(header)

        layout.addWidget(
            self.create_filter_panel()
        )

        self.table = QTableWidget(0, 5)

        self.table.setObjectName(
            "studentApplicationsTable"
        )

        self.table.setHorizontalHeaderLabels([
            "Company",
            "Position",
            "Date Applied",
            "Status",
            "Actions"
        ])

        self.table.verticalHeader().hide()

        self.table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionMode(
            QAbstractItemView.SelectionMode.NoSelection
        )

        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)

        self.table.setFocusPolicy(
            Qt.FocusPolicy.NoFocus
        )

        self.table.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.table.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        table_header = self.table.horizontalHeader()

        table_header.setDefaultAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        table_header.setHighlightSections(False)
        table_header.setFixedHeight(40)

        table_header.setSectionResizeMode(
            0, QHeaderView.ResizeMode.Stretch
        )

        table_header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )

        for column, width in [
            (2, 125),
            (3, 175),
            (4, 230)
        ]:
            table_header.setSectionResizeMode(
                column,
                QHeaderView.ResizeMode.Fixed
            )

            self.table.setColumnWidth(column, width)

        self.table.cellDoubleClicked.connect(
            self.open_selected_application
        )

        layout.addWidget(self.table)

        self.empty_state = self.create_empty_state()

        layout.addWidget(self.empty_state)
        layout.addWidget(create_separator())

        self.table_caption = create_label(
            "Showing 0 applications",
            "recordsCaption"
        )

        layout.addWidget(self.table_caption)

        return panel

    # CREATE EMPTY STATE
    def create_empty_state(self):
        panel = QWidget()

        panel.setObjectName(
            "applicationEmptyState"
        )

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(25, 30, 25, 30)
        layout.setSpacing(10)

        self.empty_title = create_label(
            "No applications yet",
            "emptyTitle",
            Qt.AlignmentFlag.AlignCenter
        )

        self.empty_description = create_label(
            "Explore internship opportunities "
            "and record your first application.",
            "emptyDescription",
            Qt.AlignmentFlag.AlignCenter,
            True
        )

        self.empty_explore_button = create_button(
            "Explore Internships",
            "primaryButton",
            lambda: self.explore_requested.emit()
        )

        self.empty_clear_button = create_button(
            "Clear Filters",
            "outlineButton",
            self.clear_filters
        )

        self.empty_clear_button.hide()

        layout.addWidget(self.empty_title)
        layout.addWidget(self.empty_description)
        layout.addSpacing(5)

        layout.addWidget(
            self.empty_explore_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            self.empty_clear_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        return panel

    # CREATE COMPANY CELL
    def create_company_cell(self, application):
        container = QWidget()

        layout = QHBoxLayout(container)
        layout.setContentsMargins(10, 6, 10, 6)
        layout.setSpacing(10)

        logo = create_company_logo(
            application["company"], 42
        )

        name = create_label(
            application["company"],
            "tableCompanyName",
            Qt.AlignmentFlag.AlignLeft
            | Qt.AlignmentFlag.AlignVCenter,
            True
        )

        layout.addWidget(logo)
        layout.addWidget(name, 1)

        return container

    # CREATE TEXT CELL
    def create_text_cell(self, value):
        label = create_label(
            value,
            "tableCellText",
            Qt.AlignmentFlag.AlignCenter,
            True
        )

        label.setContentsMargins(8, 5, 8, 5)

        return label

    # CREATE ACTION CELL
    def create_action_cell(self, application):
        container = QWidget()

        layout = QHBoxLayout(container)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(6)

        buttons = [
            (
                "View",
                "applicationViewButton",
                self.show_application_details,
                60
            ),
            (
                "Edit",
                "applicationEditButton",
                self.edit_application,
                60
            ),
            (
                "Delete",
                "applicationDeleteButton",
                self.remove_application,
                70
            )
        ]

        layout.addStretch()

        for title, object_name, callback, width in buttons:
            button = create_button(
                title,
                object_name
            )

            button.setFixedWidth(width)
            button.setFixedHeight(32)

            button.clicked.connect(
                lambda checked=False,
                record=application,
                action=callback:
                    action(record)
            )

            layout.addWidget(button)

        layout.addStretch()

        return container

    # LOAD APPLICATIONS
    def load_applications(self):
        try:
            # LOAD STUDENT APPLICATIONS
            self.applications = (
                get_student_applications(
                    self.student["id"]
                )
            )

        # HANDLE EXCEPTION
        except sqlite3.Error:
            self.load_failed = True

            self.applications = []
            self.filtered_applications = []

            self.table.clearContents()
            self.table.setRowCount(0)
            self.table.setFixedHeight(42)

            self.total_count.setText("–")
            self.progress_count.setText("–")
            self.accepted_count.setText("–")

            self.records_count.setText(
                "Unable to load"
            )

            self.table_caption.setText(
                "Unable to retrieve records."
            )

            self.empty_title.setText(
                "Unable to load applications"
            )

            self.empty_description.setText(
                "Return to this page to try again."
            )

            self.search_input.setEnabled(False)
            self.status_filter.setEnabled(False)
            self.clear_filters_button.setEnabled(False)

            self.empty_explore_button.hide()
            self.empty_clear_button.hide()

            self.empty_state.show()

            QMessageBox.warning(
                self,
                "Database Error",
                "Unable to retrieve your applications."
            )

            return

        self.load_failed = False

        self.search_input.setEnabled(True)
        self.status_filter.setEnabled(True)

        self.update_summary()
        self.apply_filters()

    # UPDATE APPLICATION SUMMARY
    def update_summary(self):
        total = len(self.applications)

        in_progress = sum(
            application["status"] in (
                "Pending",
                "Under Review",
                "Interview Scheduled"
            )
            for application in self.applications
        )

        accepted = sum(
            application["status"] == "Accepted"
            for application in self.applications
        )

        self.total_count.setText(f"{total:02d}")
        self.progress_count.setText(f"{in_progress:02d}")
        self.accepted_count.setText(f"{accepted:02d}")

    # FILTERS ACTIVE
    def filters_active(self):
        return bool(
            self.search_input.text().strip()
            or self.status_filter.currentIndex() != 0
        )

    # APPLY SEARCH AND STATUS FILTERS
    def apply_filters(self, _value=None):
        if self.load_failed:
            return

        keyword = (
            self.search_input.text()
            .strip()
            .casefold()
        )

        selected_status = (
            self.status_filter.currentText()
        )

        matches = []

        # PROCESS APPLICATION RECORDS
        for application in self.applications:
            searchable_text = " ".join([
                str(application["company"] or ""),
                str(application["position"] or ""),
                str(application["location"] or "")
            ]).casefold()

            keyword_matches = (
                keyword in searchable_text
            )

            status_matches = (
                selected_status == "All statuses"
                or application["status"] == selected_status
            )

            # CHECK APPLICATION STATUS
            if keyword_matches and status_matches:
                matches.append(application)

        self.filtered_applications = matches

        self.clear_filters_button.setEnabled(
            self.filters_active()
        )

        self.display_applications()

    # RESET APPLICATION FILTERS
    def clear_filters(self):
        self.search_input.blockSignals(True)
        self.status_filter.blockSignals(True)

        try:
            self.search_input.clear()
            self.status_filter.setCurrentIndex(0)

        finally:
            self.search_input.blockSignals(False)
            self.status_filter.blockSignals(False)

        self.apply_filters()

    # UPDATE RESULTS COUNT
    def update_results_count(self):
        total = len(self.applications)
        shown = len(self.filtered_applications)

        if self.filters_active():
            self.records_count.setText(
                f"{shown} of {total} records"
            )

        else:
            self.records_count.setText(
                f"{total} application"
                if total == 1
                else f"{total} applications"
            )

        if total == 1 and shown == 1:
            self.table_caption.setText(
                "Showing 1 application"
            )

        else:
            self.table_caption.setText(
                f"Showing {shown} of {total} applications"
            )

    # UPDATE EMPTY STATE
    def update_empty_state(self):
        total = len(self.applications)
        shown = len(self.filtered_applications)

        self.empty_state.setVisible(shown == 0)

        if shown > 0:
            return

        if total == 0:
            self.empty_title.setText(
                "No applications yet"
            )

            self.empty_description.setText(
                "Explore internship opportunities "
                "and record your first application."
            )

            self.empty_explore_button.show()
            self.empty_clear_button.hide()

        else:
            self.empty_title.setText(
                "No matching applications"
            )

            self.empty_description.setText(
                "No applications match your current search "
                "or selected status. Try adjusting your filters."
            )

            self.empty_explore_button.hide()
            self.empty_clear_button.show()

    # DISPLAY APPLICATIONS
    def display_applications(self):
        self.table.clearContents()

        total = len(self.filtered_applications)

        self.table.setRowCount(total)

        # PROCESS APPLICATION RECORDS
        for row, application in enumerate(
            self.filtered_applications
        ):
            self.table.setCellWidget(
                row, 0,
                self.create_company_cell(application)
            )

            self.table.setCellWidget(
                row, 1,
                self.create_text_cell(
                    application["position"]
                )
            )

            self.table.setCellWidget(
                row, 2,
                self.create_text_cell(
                    format_date(
                        application["application_date"]
                    )
                )
            )

            self.table.setCellWidget(
                row, 3,
                create_status_label(
                    application["status"]
                )
            )

            self.table.setCellWidget(
                row, 4,
                self.create_action_cell(application)
            )

            self.table.setRowHeight(row, 64)

        self.table.setFixedHeight(
            42 + total * 64
        )

        self.update_results_count()
        self.update_empty_state()

    # OPEN SELECTED APPLICATION
    def open_selected_application(self, row, column):
        # CHECK INPUT LENGTH
        if 0 <= row < len(self.filtered_applications):
            self.show_application_details(
                self.filtered_applications[row]
            )

    # SHOW APPLICATION DETAILS
    def show_application_details(self, application):
        dialog = ApplicationDetailsDialog(
            application,
            self
        )

        dialog.exec()

    # OPEN APPLICATION EDITOR
    def edit_application(self, application):
        dialog = EditApplicationDialog(
            application,
            self.student,
            self
        )

        # CHECK DIALOG RESULT
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.refresh()

    # REMOVE APPLICATION
    def remove_application(self, application):
        dialog = DeleteApplicationDialog(
            application,
            self
        )

        # CHECK DIALOG RESULT
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        # DELETE APPLICATION RECORD
        success, message = delete_application(
            application_id=application["id"],
            student_id=self.student["id"]
        )

        if success:
            QMessageBox.information(
                self,
                "Application Deleted",
                message
            )

            self.refresh()

        else:
            QMessageBox.warning(
                self,
                "Unable to Delete Application",
                message
            )

    # REFRESH
    def refresh(self):
        self.load_applications()

    # RESET SCROLL POSITION
    def reset_scroll(self):
        self.scroll_area.verticalScrollBar().setValue(0)