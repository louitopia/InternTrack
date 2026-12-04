import sqlite3
from pathlib import Path
from datetime import date

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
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


BASE_DIR = Path(__file__).resolve().parent

STATUS_COLORS = {
    "Pending": ("#FFF2C6", "#806000"),
    "Under Review": ("#FCE8CE", "#975C12"),
    "Interview Scheduled": ("#DFECFC", "#245E9E"),
    "Accepted": ("#DDF3E4", "#287A42"),
    "Rejected": ("#FCE1E1", "#A83A3A")
}


def format_date(value):
    try:
        return date.fromisoformat(value).strftime(
            "%b %d, %Y"
        )

    except (ValueError, TypeError):
        return str(value or "")


def create_status_label(status):
    label = QLabel(status)

    label.setAlignment(
        Qt.AlignmentFlag.AlignCenter
    )

    background, foreground = STATUS_COLORS.get(
        status,
        ("#EEEEEE", "#555555")
    )

    label.setStyleSheet(
        f"background-color: {background};"
        f"color: {foreground};"
        "border-radius: 5px;"
        "padding: 7px 9px;"
        "font-size: 11px;"
        "font-weight: bold;"
    )

    return label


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

        self.resize(650, 680)
        self.setMinimumSize(520, 450)

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            25, 25, 25, 20
        )

        main_layout.setSpacing(18)

        header_layout = QHBoxLayout()
        header_layout.setSpacing(15)

        logo = create_company_logo(
            application["company"], 75
        )

        information = QVBoxLayout()
        information.setSpacing(5)

        eyebrow = QLabel("APPLICATION DETAILS")

        eyebrow.setObjectName(
            "detailsEyebrow"
        )

        company = QLabel(
            application["company"]
        )

        company.setObjectName(
            "detailsCompany"
        )

        company.setWordWrap(True)

        position = QLabel(
            application["position"]
        )

        position.setObjectName(
            "detailsPosition"
        )

        position.setWordWrap(True)

        information.addWidget(eyebrow)
        information.addWidget(company)
        information.addWidget(position)

        header_layout.addWidget(logo)

        header_layout.addLayout(
            information, 1
        )

        main_layout.addLayout(
            header_layout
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

        content_layout = QVBoxLayout(content)

        content_layout.setContentsMargins(
            0, 0, 5, 0
        )

        content_layout.setSpacing(16)

        status_panel = QFrame()

        status_panel.setObjectName(
            "detailsSection"
        )

        status_layout = QHBoxLayout(
            status_panel
        )

        status_layout.setContentsMargins(
            18, 15, 18, 15
        )

        status_title = QLabel(
            "Application Status"
        )

        status_title.setObjectName(
            "detailsSectionTitle"
        )

        status_layout.addWidget(status_title)
        status_layout.addStretch()

        status_layout.addWidget(
            create_status_label(
                application["status"]
            )
        )

        content_layout.addWidget(
            status_panel
        )

        panel = QFrame()

        panel.setObjectName(
            "detailsSection"
        )

        panel_layout = QVBoxLayout(panel)

        panel_layout.setContentsMargins(
            18, 18, 18, 18
        )

        panel_layout.setSpacing(16)

        heading = QLabel(
            "Application Information"
        )

        heading.setObjectName(
            "detailsSectionTitle"
        )

        panel_layout.addWidget(heading)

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

        for index, (label, value) in enumerate(fields):
            grid.addWidget(
                self.create_detail_field(
                    label, value
                ),
                index // 2,
                index % 2
            )

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        panel_layout.addLayout(grid)

        panel_layout.addWidget(
            self.create_detail_field(
                "Technical Skills",
                application["technical_skills"]
                or "Not provided"
            )
        )

        panel_layout.addWidget(
            self.create_detail_field(
                "Additional Notes",
                application["notes"]
                or "No additional notes"
            )
        )

        content_layout.addWidget(panel)

        notice = QLabel(
            "This application is recorded locally "
            "in InternTrack for tracking purposes."
        )

        notice.setObjectName(
            "detailsNotice"
        )

        notice.setWordWrap(True)

        content_layout.addWidget(notice)
        content_layout.addStretch()

        scroll_area.setWidget(content)

        main_layout.addWidget(
            scroll_area, 1
        )

        footer_layout = QHBoxLayout()
        footer_layout.addStretch()

        close_button = QPushButton("Close")

        close_button.setObjectName(
            "applicationsPrimaryButton"
        )

        close_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        close_button.setFixedWidth(110)

        close_button.clicked.connect(
            self.accept
        )

        footer_layout.addWidget(
            close_button
        )

        main_layout.addLayout(
            footer_layout
        )

        self.setStyleSheet(
            (BASE_DIR / "applications.qss").read_text(
                encoding="utf-8"
            )
        )

    def create_detail_field(self, label_text, value):
        container = QWidget()

        layout = QVBoxLayout(container)

        layout.setContentsMargins(
            0, 0, 0, 0
        )

        layout.setSpacing(5)

        label = QLabel(label_text)

        label.setObjectName(
            "detailsFieldLabel"
        )

        value_label = QLabel(str(value))

        value_label.setObjectName(
            "detailsFieldValue"
        )

        value_label.setTextFormat(
            Qt.TextFormat.PlainText
        )

        value_label.setWordWrap(True)

        value_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        layout.addWidget(label)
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

        self.scroll_area.setObjectName(
            "applicationsScroll"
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
            "applicationsContent"
        )

        content_layout = QVBoxLayout(content)

        content_layout.setContentsMargins(
            35, 30, 35, 25
        )

        content_layout.setSpacing(22)

        content_layout.addWidget(
            self.create_page_heading()
        )

        content_layout.addLayout(
            self.create_summary_cards()
        )

        content_layout.addWidget(
            self.create_applications_table()
        )

        content_layout.addStretch()

        footer = QLabel(
            "InternTrack © 2026 · Bingil's CS26 Project"
        )

        footer.setObjectName(
            "applicationsFooter"
        )

        footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        content_layout.addWidget(footer)

        self.scroll_area.setWidget(content)

        main_layout.addWidget(
            self.scroll_area
        )

        self.setStyleSheet(
            (BASE_DIR / "applications.qss").read_text(
                encoding="utf-8"
            )
        )

    def create_page_heading(self):
        panel = QFrame()

        panel.setObjectName(
            "applicationsHero"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            30, 28, 30, 28
        )

        layout.setSpacing(8)

        eyebrow = QLabel(
            "YOUR INTERNSHIP JOURNEY"
        )

        eyebrow.setObjectName(
            "applicationsEyebrow"
        )

        title = QLabel(
            "My applications."
        )

        title.setObjectName(
            "applicationsTitle"
        )

        description = QLabel(
            "Manage your internship applications "
            "and keep track of your progress."
        )

        description.setObjectName(
            "applicationsSubtitle"
        )

        description.setWordWrap(True)

        layout.addWidget(eyebrow)
        layout.addWidget(title)
        layout.addWidget(description)

        return panel

    def create_summary_card(
        self,
        symbol,
        title,
        description,
        highlighted=False
    ):
        panel = QFrame()

        panel.setObjectName(
            "applicationsSummaryGold"
            if highlighted
            else "applicationsSummaryCard"
        )

        panel.setMinimumHeight(140)

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            22, 18, 22, 18
        )

        layout.setSpacing(7)

        heading_layout = QHBoxLayout()

        heading = QLabel(title)

        heading.setObjectName(
            "summaryCardTitle"
        )

        icon = QLabel(symbol)

        icon.setObjectName(
            "summaryCardIcon"
        )

        heading_layout.addWidget(heading)
        heading_layout.addStretch()
        heading_layout.addWidget(icon)

        value = QLabel("0")

        value.setObjectName(
            "summaryCardValue"
        )

        subtitle = QLabel(description)

        subtitle.setObjectName(
            "summaryCardDescription"
        )

        subtitle.setWordWrap(True)

        layout.addLayout(heading_layout)
        layout.addWidget(value)
        layout.addWidget(subtitle)

        return panel, value

    def create_summary_cards(self):
        layout = QHBoxLayout()
        layout.setSpacing(18)

        total_card, self.total_count = (
            self.create_summary_card(
                "▤",
                "Total Applications",
                "All recorded applications",
                True
            )
        )

        progress_card, self.progress_count = (
            self.create_summary_card(
                "◷",
                "In Progress",
                "Pending, review, and interviews"
            )
        )

        accepted_card, self.accepted_count = (
            self.create_summary_card(
                "✓",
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
            22, 20, 22, 22
        )

        layout.setSpacing(18)

        heading_layout = QHBoxLayout()

        information = QVBoxLayout()
        information.setSpacing(4)

        heading = QLabel(
            "Application Records"
        )

        heading.setObjectName(
            "applicationRecordsTitle"
        )

        description = QLabel(
            "All internship applications recorded "
            "under your student account."
        )

        description.setObjectName(
            "applicationRecordsDescription"
        )

        description.setWordWrap(True)

        information.addWidget(heading)
        information.addWidget(description)

        self.records_count = QLabel(
            "0 applications"
        )

        self.records_count.setObjectName(
            "applicationRecordsCount"
        )

        heading_layout.addLayout(
            information, 1
        )

        heading_layout.addWidget(
            self.records_count
        )

        layout.addLayout(
            heading_layout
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

        self.table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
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
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        header = self.table.horizontalHeader()

        header.setHighlightSections(False)
        header.setFixedHeight(44)

        header.setDefaultAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        header.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.Stretch
        )

        for column, width in [
            (2, 125),
            (3, 170),
            (4, 95)
        ]:
            header.setSectionResizeMode(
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

        self.empty_state = self.create_empty_state()

        layout.addWidget(self.empty_state)

        return panel

    def create_empty_state(self):
        panel = QFrame()

        panel.setObjectName(
            "applicationsEmptyState"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            25, 35, 25, 35
        )

        layout.setSpacing(10)

        icon = QLabel("▱")

        icon.setObjectName(
            "applicationsEmptyIcon"
        )

        icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        title = QLabel(
            "No applications yet"
        )

        title.setObjectName(
            "applicationsEmptyTitle"
        )

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        description = QLabel(
            "Explore internship opportunities "
            "and record your first application."
        )

        description.setObjectName(
            "applicationsEmptyDescription"
        )

        description.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        description.setWordWrap(True)

        explore_button = QPushButton(
            "Explore Internships  ›"
        )

        explore_button.setObjectName(
            "applicationsPrimaryButton"
        )

        explore_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        explore_button.clicked.connect(
            lambda: self.explore_requested.emit()
        )

        layout.addWidget(icon)
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addSpacing(8)

        layout.addWidget(
            explore_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.empty_title = title
        self.empty_description = description
        self.empty_explore_button = explore_button

        return panel

    def load_applications(self):
        connection = None

        try:
            connection = get_connection()

            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    id,
                    student_id,
                    internship_id,
                    company,
                    position,
                    location,
                    application_date,
                    contact_number,
                    arrangement,
                    technical_skills,
                    notes,
                    status,
                    created_at,
                    updated_at
                FROM applications
                WHERE student_id = ?
                ORDER BY application_date DESC,
                         id DESC
            """, (self.student["id"],))

            self.applications = [
                dict(row)
                for row in cursor.fetchall()
            ]

        except sqlite3.Error:
            self.applications = []

            self.table.setRowCount(0)
            self.table.setFixedHeight(45)

            self.total_count.setText("–")
            self.progress_count.setText("–")
            self.accepted_count.setText("–")

            self.records_count.setText(
                "Unable to load"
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

        finally:
            if connection is not None:
                connection.close()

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

        self.total_count.setText(str(total))

        self.progress_count.setText(
            str(in_progress)
        )

        self.accepted_count.setText(
            str(accepted)
        )

        self.records_count.setText(
            f"{total} application"
            if total == 1
            else f"{total} applications"
        )

    def create_company_cell(self, application):
        container = QWidget()

        layout = QHBoxLayout(container)

        layout.setContentsMargins(
            8, 6, 8, 6
        )

        layout.setSpacing(10)

        logo = create_company_logo(
            application["company"], 42
        )

        company = QLabel(
            application["company"]
        )

        company.setObjectName(
            "tableCompanyName"
        )

        company.setTextFormat(
            Qt.TextFormat.PlainText
        )

        company.setAlignment(
            Qt.AlignmentFlag.AlignLeft
            | Qt.AlignmentFlag.AlignVCenter
        )

        company.setWordWrap(True)

        layout.addWidget(logo)

        layout.addWidget(
            company, 1
        )

        return container

    def create_text_cell(self, value):
        label = QLabel(str(value))

        label.setObjectName(
            "tableCellText"
        )

        label.setTextFormat(
            Qt.TextFormat.PlainText
        )

        label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        label.setWordWrap(True)

        label.setContentsMargins(
            8, 5, 8, 5
        )

        return label

    def create_status_cell(self, status):
        container = QWidget()

        layout = QHBoxLayout(container)

        layout.setContentsMargins(
            8, 6, 8, 6
        )

        layout.addWidget(
            create_status_label(status)
        )

        return container

    def create_action_cell(self, application):
        container = QWidget()

        layout = QHBoxLayout(container)

        layout.setContentsMargins(
            8, 6, 8, 6
        )

        button = QPushButton("View")

        button.setObjectName(
            "applicationsViewButton"
        )

        button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        button.clicked.connect(
            lambda checked=False, record=application:
                self.show_application_details(record)
        )

        layout.addWidget(button)

        return container

    def display_applications(self):
        self.table.clearContents()

        total = len(self.applications)

        self.table.setRowCount(total)

        self.empty_title.setText(
            "No applications yet"
        )

        self.empty_description.setText(
            "Explore internship opportunities "
            "and record your first application."
        )

        self.empty_explore_button.show()

        for row, application in enumerate(
            self.applications
        ):
            self.table.setCellWidget(
                row,
                0,
                self.create_company_cell(
                    application
                )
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
                self.create_status_cell(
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
                row, 75
            )

        self.table.setFixedHeight(
            45 + total * 75
        )

        self.empty_state.setVisible(
            total == 0
        )

    def open_selected_application(self, row, column):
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