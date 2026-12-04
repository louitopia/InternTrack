from datetime import date
import sqlite3

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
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

from ui_theme import (
    CampusBackground,
    PageHeading,
    create_label,
    create_button,
    create_separator,
    create_status_label,
    create_footer,
    load_stylesheet,
    set_window_icon
)


def format_date(value):
    try:
        return date.fromisoformat(value).strftime(
            "%b %d, %Y"
        )

    except (ValueError, TypeError):
        return str(value or "")


def get_student_applications(student_id):
    connection = get_connection()

    try:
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
        connection.close()


class ApplicationDetailsDialog(QDialog):
    def __init__(self, application, parent=None):
        super().__init__(parent)

        self.application = application

        self.setObjectName(
            "applicationDetailsDialog"
        )

        self.setWindowTitle(
            "InternTrack | Application Details"
        )

        self.resize(650, 620)
        self.setMinimumSize(520, 450)

        set_window_icon(self)

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            26, 24, 26, 20
        )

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

        header.addLayout(
            information, 1
        )

        main_layout.addLayout(header)

        main_layout.addWidget(
            create_separator()
        )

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

        layout.setContentsMargins(
            0, 0, 6, 0
        )

        layout.setSpacing(16)

        status_panel = QFrame()

        status_panel.setObjectName(
            "detailsStatusPanel"
        )

        status_layout = QHBoxLayout(
            status_panel
        )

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
                format_date(
                    application["application_date"]
                )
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
                application["contact_number"]
                or "Not provided"
            )
        ]

        for index, (name, value) in enumerate(fields):
            grid.addWidget(
                self.create_detail_field(
                    name, value
                ),
                index // 2,
                index % 2
            )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        layout.addLayout(grid)

        layout.addWidget(
            create_separator()
        )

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
                "This application is recorded locally in InternTrack. "
                "It is not submitted directly to the company.",
                "detailsNotice",
                word_wrap=True
            )
        )

        layout.addStretch()

        scroll_area.setWidget(content)

        main_layout.addWidget(
            scroll_area, 1
        )

        main_layout.addWidget(
            create_separator()
        )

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

        self.setStyleSheet(
            load_stylesheet("dashboard.qss")
            + load_stylesheet("applications.qss")
        )

    def create_detail_field(self, name, value):
        container = QWidget()

        layout = QVBoxLayout(container)

        layout.setContentsMargins(
            0, 0, 0, 0
        )

        layout.setSpacing(6)

        layout.addWidget(
            create_label(
                name,
                "detailsFieldLabel"
            )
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


class ApplicationsPage(QWidget):
    explore_requested = pyqtSignal()

    def __init__(self, student):
        super().__init__()

        self.student = student

        self.applications = []

        self.setObjectName(
            "applicationsPage"
        )

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            0, 0, 0, 0
        )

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

        layout.setContentsMargins(
            36, 22, 36, 12
        )

        layout.setSpacing(20)

        layout.addWidget(
            PageHeading(
                "INTERNSHIP MANAGEMENT",
                "My applications.",
                "Manage your internship records and monitor your progress."
            )
        )

        layout.addLayout(
            self.create_summary_cards()
        )

        layout.addWidget(
            self.create_applications_table()
        )

        layout.addStretch()

        layout.addWidget(
            create_footer()
        )

        self.scroll_area.setWidget(content)

        main_layout.addWidget(
            self.scroll_area
        )

        self.setStyleSheet(
            load_stylesheet("dashboard.qss")
            + load_stylesheet("applications.qss")
        )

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

        layout.setContentsMargins(
            20, 16, 20, 16
        )

        layout.setSpacing(6)

        layout.addWidget(
            create_label(
                title,
                "summaryCardTitle"
            )
        )

        value = create_label(
            "00",
            "summaryCardValue"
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

    def create_applications_table(self):
        panel = QFrame()

        panel.setObjectName(
            "applicationRecordsPanel"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            22, 20, 22, 18
        )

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
                "All internship applications recorded under your student account.",
                "applicationRecordsDescription",
                word_wrap=True
            )
        )

        header.addLayout(
            information, 1
        )

        self.records_count = create_label(
            "0 applications",
            "applicationRecordsCount"
        )

        header.addWidget(
            self.records_count
        )

        layout.addLayout(header)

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

        self.table.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.table.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        table_header = (
            self.table.horizontalHeader()
        )

        table_header.setDefaultAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        table_header.setFixedHeight(38)

        table_header.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Stretch
        )

        table_header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.Stretch
        )

        for column, width in [
            (2, 135),
            (3, 175),
            (4, 100)
        ]:
            table_header.setSectionResizeMode(
                column,
                QHeaderView.ResizeMode.Fixed
            )

            self.table.setColumnWidth(
                column, width
            )

        self.table.cellDoubleClicked.connect(
            self.open_selected_application
        )

        layout.addWidget(self.table)

        self.empty_state = (
            self.create_empty_state()
        )

        layout.addWidget(self.empty_state)

        layout.addWidget(
            create_separator()
        )

        self.table_caption = create_label(
            "Showing 0 applications",
            "recordsCaption"
        )

        layout.addWidget(
            self.table_caption
        )

        return panel

    def create_empty_state(self):
        panel = QWidget()

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            25, 30, 25, 30
        )

        layout.setSpacing(10)

        self.empty_title = create_label(
            "No applications yet",
            "emptyTitle",
            Qt.AlignmentFlag.AlignCenter
        )

        self.empty_description = create_label(
            "Explore internship opportunities and record your first application.",
            "emptyDescription",
            Qt.AlignmentFlag.AlignCenter,
            True
        )

        self.empty_explore_button = create_button(
            "Explore Internships",
            "primaryButton",
            lambda: self.explore_requested.emit()
        )

        layout.addWidget(
            self.empty_title
        )

        layout.addWidget(
            self.empty_description
        )

        layout.addSpacing(5)

        layout.addWidget(
            self.empty_explore_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        return panel

    def create_company_cell(self, application):
        container = QWidget()

        layout = QHBoxLayout(container)

        layout.setContentsMargins(
            10, 6, 10, 6
        )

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

    def create_text_cell(self, value):
        label = create_label(
            value,
            "tableCellText",
            Qt.AlignmentFlag.AlignCenter,
            True
        )

        label.setContentsMargins(
            8, 5, 8, 5
        )

        return label

    def create_action_cell(self, application):
        container = QWidget()

        layout = QHBoxLayout(container)

        layout.setContentsMargins(
            8, 6, 8, 6
        )

        button = create_button(
            "View",
            "outlineButton"
        )

        button.clicked.connect(
            lambda checked=False, record=application:
                self.show_application_details(record)
        )

        layout.addWidget(button)

        return container

    def load_applications(self):
        try:
            self.applications = (
                get_student_applications(
                    self.student["id"]
                )
            )

        except sqlite3.Error:
            self.applications = []

            self.table.setRowCount(0)
            self.table.setFixedHeight(40)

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

            self.empty_explore_button.hide()

            self.empty_state.show()

            QMessageBox.warning(
                self,
                "Database Error",
                "Unable to retrieve your applications."
            )

            return

        self.update_summary()
        self.display_applications()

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

        self.total_count.setText(
            f"{total:02d}"
        )

        self.progress_count.setText(
            f"{in_progress:02d}"
        )

        self.accepted_count.setText(
            f"{accepted:02d}"
        )

        self.records_count.setText(
            f"{total} application"
            if total == 1
            else f"{total} applications"
        )

    def display_applications(self):
        self.table.clearContents()

        total = len(self.applications)

        self.table.setRowCount(total)

        self.empty_title.setText(
            "No applications yet"
        )

        self.empty_description.setText(
            "Explore internship opportunities and record your first application."
        )

        self.empty_explore_button.show()

        for row, application in enumerate(
            self.applications
        ):
            self.table.setCellWidget(
                row,
                0,
                self.create_company_cell(application)
            )

            self.table.setCellWidget(
                row,
                1,
                self.create_text_cell(
                    application["position"]
                )
            )

            self.table.setCellWidget(
                row,
                2,
                self.create_text_cell(
                    format_date(
                        application["application_date"]
                    )
                )
            )

            self.table.setCellWidget(
                row,
                3,
                create_status_label(
                    application["status"]
                )
            )

            self.table.setCellWidget(
                row,
                4,
                self.create_action_cell(
                    application
                )
            )

            self.table.setRowHeight(
                row, 64
            )

        self.table.setFixedHeight(
            40 + total * 64
        )

        self.empty_state.setVisible(
            total == 0
        )

        self.table_caption.setText(
            f"Showing {total} of {total} applications"
        )

    def open_selected_application(
        self,
        row,
        column
    ):
        if 0 <= row < len(self.applications):
            self.show_application_details(
                self.applications[row]
            )

    def show_application_details(self, application):
        dialog = ApplicationDetailsDialog(
            application,
            self
        )

        dialog.exec()

    def refresh(self):
        self.load_applications()

    def reset_scroll(self):
        self.scroll_area.verticalScrollBar().setValue(0)