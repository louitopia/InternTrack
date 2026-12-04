from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QScrollArea,
    QDialog
)

from internships import internships


BASE_DIR = Path(__file__).resolve().parent
LOGO_DIR = BASE_DIR / "assets" / "company_logo"

COMPANY_LOGOS = {
    "Inventiv": "inventiv.jpg",
    "Ingenuity Software": "ingenuity.jpg",
    "Lane Systems": "lane_systems.jpg",
    "Cento Software Solutions": "cento.jpg",
    "Innocube Technologies": "innocube.jpg",
    "Segworks Technologies": "segworks.jpg",
    "Intelemon": "intelemon.jpg",
    "IdeaHub Solutions": "ideahub.png",
    "RAG IT Solutions": "rag.jpg",
    "Aquila Softwares": "aquila.jpg"
}


def create_company_logo(company, size=60):
    logo = QLabel()
    logo.setObjectName("companyLogo")
    logo.setFixedSize(size, size)

    logo.setAlignment(
        Qt.AlignmentFlag.AlignCenter
    )

    filename = COMPANY_LOGOS.get(company)

    if filename:
        pixmap = QPixmap(
            str(LOGO_DIR / filename)
        )

        if not pixmap.isNull():
            logo.setPixmap(
                pixmap.scaled(
                    size - 12,
                    size - 12,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

            return logo

    initials = "".join(
        word[0]
        for word in company.split()[:2]
    ).upper()

    logo.setText(initials)

    return logo


class InternshipDetailsDialog(QDialog):
    def __init__(self, internship, parent=None):
        super().__init__(parent)

        self.internship = internship

        self.setObjectName("internshipDialog")

        self.setWindowTitle(
            "InternTrack | Internship Details"
        )

        self.setFixedSize(560, 490)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 28, 30, 28)
        layout.setSpacing(20)

        company_layout = QHBoxLayout()
        company_layout.setSpacing(16)

        logo = create_company_logo(
            internship["company"], 76
        )

        company_information = QVBoxLayout()
        company_information.setSpacing(5)

        company_name = QLabel(
            internship["company"]
        )

        company_name.setObjectName(
            "dialogCompany"
        )

        company_name.setWordWrap(True)

        location = QLabel(
            internship["location"]
        )

        location.setObjectName(
            "dialogLocation"
        )

        company_information.addWidget(
            company_name
        )

        company_information.addWidget(
            location
        )

        company_layout.addWidget(logo)

        company_layout.addLayout(
            company_information, 1
        )

        layout.addLayout(company_layout)

        separator = QFrame()

        separator.setObjectName(
            "internshipSeparator"
        )

        separator.setFixedHeight(1)

        layout.addWidget(separator)

        position_label = QLabel(
            "INTERNSHIP POSITION"
        )

        position_label.setObjectName(
            "dialogEyebrow"
        )

        position = QLabel(
            internship["position"]
        )

        position.setObjectName(
            "dialogPosition"
        )

        position.setWordWrap(True)

        description_label = QLabel(
            "About the internship"
        )

        description_label.setObjectName(
            "dialogSectionTitle"
        )

        description = QLabel(
            internship["description"]
        )

        description.setObjectName(
            "dialogDescription"
        )

        description.setWordWrap(True)

        location_label = QLabel(
            "Location"
        )

        location_label.setObjectName(
            "dialogSectionTitle"
        )

        location_value = QLabel(
            internship["location"]
        )

        location_value.setObjectName(
            "dialogDescription"
        )

        notice = QLabel(
            "This is a preset internship listing. "
            "Contact the company directly to confirm "
            "availability and requirements."
        )

        notice.setObjectName(
            "internshipNotice"
        )

        notice.setWordWrap(True)

        layout.addWidget(position_label)
        layout.addWidget(position)
        layout.addWidget(description_label)
        layout.addWidget(description)
        layout.addWidget(location_label)
        layout.addWidget(location_value)
        layout.addWidget(notice)

        layout.addStretch()

        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)

        close_button = QPushButton("Close")

        close_button.setObjectName(
            "internshipSecondaryButton"
        )

        close_button.clicked.connect(
            self.reject
        )

        self.apply_button = QPushButton(
            "Apply Now"
        )

        self.apply_button.setObjectName(
            "internshipPrimaryButton"
        )

        self.apply_button.setEnabled(False)

        self.apply_button.setToolTip(
            "Application form will be available "
            "in the next development milestone."
        )

        button_layout.addWidget(close_button)
        button_layout.addWidget(self.apply_button)

        layout.addLayout(button_layout)

        with open(
            BASE_DIR / "internships.qss",
            "r",
            encoding="utf-8"
        ) as file:
            self.setStyleSheet(file.read())


class InternshipCard(QFrame):
    def __init__(self, internship, parent=None):
        super().__init__(parent)

        self.internship = internship

        self.setObjectName(
            "internshipCard"
        )

        self.setMinimumHeight(250)

        layout = QVBoxLayout(self)

        layout.setContentsMargins(
            20, 20, 20, 20
        )

        layout.setSpacing(14)

        company_layout = QHBoxLayout()
        company_layout.setSpacing(12)

        logo = create_company_logo(
            internship["company"]
        )

        company_information = QVBoxLayout()
        company_information.setSpacing(4)

        company_name = QLabel(
            internship["company"]
        )

        company_name.setObjectName(
            "internshipCompany"
        )

        company_name.setWordWrap(True)

        location = QLabel(
            internship["location"]
        )

        location.setObjectName(
            "internshipLocation"
        )

        company_information.addWidget(
            company_name
        )

        company_information.addWidget(
            location
        )

        company_layout.addWidget(logo)

        company_layout.addLayout(
            company_information, 1
        )

        layout.addLayout(company_layout)

        position = QLabel(
            internship["position"]
        )

        position.setObjectName(
            "internshipPosition"
        )

        position.setWordWrap(True)

        description = QLabel(
            internship["description"]
        )

        description.setObjectName(
            "internshipDescription"
        )

        description.setWordWrap(True)

        category_layout = QHBoxLayout()

        category = QLabel(
            "Internship"
        )

        category.setObjectName(
            "internshipTag"
        )

        category_layout.addWidget(category)
        category_layout.addStretch()

        layout.addSpacing(4)
        layout.addWidget(position)
        layout.addWidget(description)
        layout.addLayout(category_layout)

        layout.addStretch()

        separator = QFrame()

        separator.setObjectName(
            "internshipSeparator"
        )

        separator.setFixedHeight(1)

        layout.addWidget(separator)

        details_button = QPushButton(
            "View Details  ›"
        )

        details_button.setObjectName(
            "internshipPrimaryButton"
        )

        details_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        details_button.clicked.connect(
            self.show_details
        )

        layout.addWidget(details_button)

    def show_details(self):
        dialog = InternshipDetailsDialog(
            self.internship,
            self
        )

        dialog.exec()


class InternshipsPage(QWidget):
    def __init__(self):
        super().__init__()

        self.setObjectName(
            "internshipsPage"
        )

        self.internships = internships

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.scroll_area = QScrollArea()

        self.scroll_area.setObjectName(
            "internshipsScroll"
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
            "internshipsContent"
        )

        content_layout = QVBoxLayout(content)

        content_layout.setContentsMargins(
            35, 30, 35, 25
        )

        content_layout.setSpacing(24)

        content_layout.addWidget(
            self.create_page_heading()
        )

        content_layout.addWidget(
            self.create_search_panel()
        )

        results_layout = QHBoxLayout()

        results_heading = QLabel(
            "Internship Opportunities"
        )

        results_heading.setObjectName(
            "internshipsResultsHeading"
        )

        self.results_count = QLabel()

        self.results_count.setObjectName(
            "internshipsResultsCount"
        )

        results_layout.addWidget(
            results_heading
        )

        results_layout.addStretch()

        results_layout.addWidget(
            self.results_count
        )

        content_layout.addLayout(results_layout)

        self.cards_container = QWidget()

        self.cards_container.setObjectName(
            "internshipCardsContainer"
        )

        self.cards_layout = QGridLayout(
            self.cards_container
        )

        self.cards_layout.setContentsMargins(
            0, 0, 0, 0
        )

        self.cards_layout.setHorizontalSpacing(18)
        self.cards_layout.setVerticalSpacing(18)

        self.cards_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        for column in range(3):
            self.cards_layout.setColumnStretch(
                column, 1
            )

        content_layout.addWidget(
            self.cards_container
        )

        self.empty_state = self.create_empty_state()

        content_layout.addWidget(
            self.empty_state
        )

        content_layout.addStretch()

        footer = QLabel(
            "InternTrack © 2026 · Bingil's CS26 Project"
        )

        footer.setObjectName(
            "internshipsFooter"
        )

        footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        content_layout.addWidget(footer)

        self.scroll_area.setWidget(content)

        main_layout.addWidget(
            self.scroll_area
        )

        with open(
            BASE_DIR / "internships.qss",
            "r",
            encoding="utf-8"
        ) as file:
            self.setStyleSheet(file.read())

        self.search_input.textChanged.connect(
            self.search_internships
        )

        self.display_internships(
            self.internships
        )

    def create_page_heading(self):
        panel = QFrame()

        panel.setObjectName(
            "internshipsHero"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            30, 28, 30, 28
        )

        layout.setSpacing(8)

        eyebrow = QLabel(
            "DISCOVER OPPORTUNITIES"
        )

        eyebrow.setObjectName(
            "internshipsEyebrow"
        )

        title = QLabel(
            "Explore internships."
        )

        title.setObjectName(
            "internshipsTitle"
        )

        description = QLabel(
            "Find opportunities that align with "
            "your skills and career interests."
        )

        description.setObjectName(
            "internshipsSubtitle"
        )

        description.setWordWrap(True)

        layout.addWidget(eyebrow)
        layout.addWidget(title)
        layout.addWidget(description)

        return panel

    def create_search_panel(self):
        panel = QFrame()

        panel.setObjectName(
            "internshipsSearchPanel"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            20, 18, 20, 18
        )

        layout.setSpacing(10)

        heading = QLabel(
            "Find an internship"
        )

        heading.setObjectName(
            "internshipsSearchHeading"
        )

        search_layout = QHBoxLayout()
        search_layout.setSpacing(10)

        self.search_input = QLineEdit()

        self.search_input.setObjectName(
            "internshipsSearchInput"
        )

        self.search_input.setPlaceholderText(
            "Search by company, position, or location..."
        )

        self.search_input.setMinimumHeight(44)

        self.clear_button = QPushButton(
            "Clear"
        )

        self.clear_button.setObjectName(
            "internshipSecondaryButton"
        )

        self.clear_button.setFixedWidth(90)

        self.clear_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.clear_button.clicked.connect(
            self.clear_search
        )

        search_layout.addWidget(
            self.search_input, 1
        )

        search_layout.addWidget(
            self.clear_button
        )

        layout.addWidget(heading)

        layout.addLayout(search_layout)

        return panel

    def create_empty_state(self):
        panel = QFrame()

        panel.setObjectName(
            "internshipsEmptyState"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            30, 45, 30, 45
        )

        layout.setSpacing(12)

        title = QLabel(
            "No matching internships"
        )

        title.setObjectName(
            "internshipsEmptyTitle"
        )

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        description = QLabel(
            "Try searching for another company, "
            "position, or location."
        )

        description.setObjectName(
            "internshipsEmptyDescription"
        )

        description.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        description.setWordWrap(True)

        reset_button = QPushButton(
            "Show All Internships"
        )

        reset_button.setObjectName(
            "internshipPrimaryButton"
        )

        reset_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        reset_button.clicked.connect(
            self.clear_search
        )

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addSpacing(8)

        layout.addWidget(
            reset_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        return panel

    def display_internships(self, records):
        while self.cards_layout.count():
            item = self.cards_layout.takeAt(0)

            widget = item.widget()

            if widget is not None:
                widget.hide()
                widget.deleteLater()

        total = len(records)

        self.results_count.setText(
            f"Showing {total} of "
            f"{len(self.internships)} internships"
        )

        self.cards_container.setVisible(
            total > 0
        )

        self.empty_state.setVisible(
            total == 0
        )

        for index, internship in enumerate(records):
            card = InternshipCard(
                internship,
                self.cards_container
            )

            row = index // 3
            column = index % 3

            self.cards_layout.addWidget(
                card,
                row,
                column
            )

    def search_internships(self, text):
        search_text = text.strip().casefold()

        matching_internships = []

        for internship in self.internships:
            searchable_text = " ".join([
                internship["company"],
                internship["position"],
                internship["location"]
            ]).casefold()

            if search_text in searchable_text:
                matching_internships.append(
                    internship
                )

        self.display_internships(
            matching_internships
        )

    def clear_search(self):
        self.search_input.clear()

    def reset_scroll(self):
        self.scroll_area.verticalScrollBar().setValue(0)