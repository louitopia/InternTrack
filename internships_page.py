from ui_theme import apply_stylesheets

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QScrollArea,
    QDialog
)

from internships import internships
from application_form import ApplicationForm

from ui_theme import (
    ASSETS_DIR,
    CampusBackground,
    PageHeading,
    create_label,
    create_button,
    create_separator,
    set_window_icon
)


LOGO_DIR = ASSETS_DIR / "company_logo"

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


# DISPLAY COMPANY LOGO
def create_company_logo(company, size=60):
    logo = QLabel()

    logo.setObjectName("companyLogo")
    logo.setFixedSize(size, size)

    logo.setAlignment(
        Qt.AlignmentFlag.AlignCenter
    )

    filename = COMPANY_LOGOS.get(company)

    if filename:
        # LOAD IMAGE
        pixmap = QPixmap(
            str(LOGO_DIR / filename)
        )

        if not pixmap.isNull():
            logo.setPixmap(
                pixmap.scaled(
                    size - 10,
                    size - 10,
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


# INTERNSHIP DETAILS DIALOG CLASS
class InternshipDetailsDialog(QDialog):
    # INITIALIZE COMPONENT
    def __init__(self, internship, parent=None):
        super().__init__(parent)

        self.internship = internship

        self.setObjectName("internshipDialog")

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Internship Details"
        )

        self.resize(620, 500)

        # SET MINIMUM WINDOW SIZE
        self.setMinimumSize(500, 400)

        set_window_icon(self)

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            26, 24, 26, 24
        )

        # SET LAYOUT SPACING
        layout.setSpacing(18)

        # CREATE HORIZONTAL LAYOUT
        header = QHBoxLayout()

        header.setSpacing(15)

        logo = create_company_logo(
            internship["company"], 76
        )

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()

        # SET LAYOUT SPACING
        information.setSpacing(5)

        information.addWidget(
            create_label(
                "INTERNSHIP DETAILS",
                "dialogEyebrow"
            )
        )

        information.addWidget(
            create_label(
                internship["company"],
                "dialogCompany",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                internship["location"],
                "dialogLocation",
                word_wrap=True
            )
        )

        header.addWidget(logo)
        header.addLayout(information, 1)

        layout.addLayout(header)

        layout.addWidget(
            create_separator()
        )

        # CREATE SCROLL AREA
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
            "internshipDialogContent"
        )

        # CREATE VERTICAL LAYOUT
        body = QVBoxLayout(content)

        # SET LAYOUT MARGINS
        body.setContentsMargins(0, 0, 8, 0)
        # SET LAYOUT SPACING
        body.setSpacing(12)

        body.addWidget(
            create_label(
                "INTERNSHIP POSITION",
                "dialogEyebrow"
            )
        )

        body.addWidget(
            create_label(
                internship["position"],
                "dialogPosition",
                word_wrap=True
            )
        )

        body.addSpacing(5)

        body.addWidget(
            create_label(
                "About the internship",
                "dialogSectionTitle"
            )
        )

        body.addWidget(
            create_label(
                internship["description"],
                "dialogDescription",
                word_wrap=True
            )
        )

        body.addWidget(
            create_label(
                "Location",
                "dialogSectionTitle"
            )
        )

        body.addWidget(
            create_label(
                internship["location"],
                "dialogDescription",
                word_wrap=True
            )
        )

        body.addSpacing(5)

        body.addWidget(
            create_label(
                "This is a preset internship listing. "
                "Contact the company directly to confirm "
                "availability and requirements.",
                "internshipNotice",
                word_wrap=True
            )
        )

        body.addStretch()

        scroll_area.setWidget(content)

        layout.addWidget(scroll_area, 1)

        layout.addWidget(
            create_separator()
        )

        # CREATE HORIZONTAL LAYOUT
        buttons = QHBoxLayout()

        buttons.addStretch()

        close_button = create_button(
            "Close",
            "outlineButton",
            self.reject
        )

        self.apply_button = create_button(
            "Apply Now",
            "primaryButton",
            self.open_application_form
        )

        close_button.setMinimumWidth(100)
        self.apply_button.setMinimumWidth(130)

        buttons.addWidget(close_button)
        buttons.addWidget(self.apply_button)

        layout.addLayout(buttons)

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "internships.qss"
        )

    # OPEN APPLICATION FORM
    def open_application_form(self):
        logo = create_company_logo(
            self.internship["company"], 72
        )

        form = ApplicationForm(
            self.internship,
            logo,
            self
        )

        # CHECK DIALOG RESULT
        if form.exec() == QDialog.DialogCode.Accepted:
            # ACCEPT DIALOG
            self.accept()


# INTERNSHIP CARD CLASS
class InternshipCard(QFrame):
    # INITIALIZE COMPONENT
    def __init__(self, internship, parent=None):
        super().__init__(parent)

        self.internship = internship

        self.setObjectName("internshipCard")

        self.setMinimumHeight(235)

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            18, 17, 18, 16
        )

        # SET LAYOUT SPACING
        layout.setSpacing(12)

        # CREATE HORIZONTAL LAYOUT
        company_layout = QHBoxLayout()

        company_layout.setSpacing(12)

        logo = create_company_logo(
            internship["company"], 52
        )

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()

        # SET LAYOUT SPACING
        information.setSpacing(4)

        information.addWidget(
            create_label(
                internship["company"],
                "internshipCompany",
                word_wrap=True
            )
        )

        information.addWidget(
            create_label(
                internship["location"],
                "internshipLocation",
                word_wrap=True
            )
        )

        company_layout.addWidget(logo)
        company_layout.addLayout(information, 1)

        layout.addLayout(company_layout)

        layout.addWidget(
            create_separator()
        )

        layout.addWidget(
            create_label(
                internship["position"],
                "internshipPosition",
                word_wrap=True
            )
        )

        description = create_label(
            internship["description"],
            "internshipDescription",
            word_wrap=True
        )

        layout.addWidget(description)

        layout.addStretch()

        # CREATE HORIZONTAL LAYOUT
        footer = QHBoxLayout()

        category = create_label(
            "INTERNSHIP",
            "internshipTag"
        )

        footer.addWidget(category)
        footer.addStretch()

        details_button = create_button(
            "View Details ↗",
            "outlineButton",
            self.show_details
        )

        footer.addWidget(details_button)

        layout.addLayout(footer)

    # SHOW DETAILS
    def show_details(self):
        dialog = InternshipDetailsDialog(
            self.internship,
            self
        )

        # OPEN MODAL DIALOG
        dialog.exec()


# INTERNSHIPS PAGE CLASS
class InternshipsPage(QWidget):
    # INITIALIZE COMPONENT
    def __init__(self):
        super().__init__()

        self.setObjectName("internshipsPage")

        self.internships = internships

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

        content = CampusBackground()

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(content)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            36, 22, 36, 12
        )

        # SET LAYOUT SPACING
        layout.setSpacing(20)

        layout.addWidget(
            PageHeading(
                "INTERNSHIP DIRECTORY",
                "Explore internships.",
                "Discover opportunities aligned with your skills and career interests."
            )
        )

        layout.addWidget(
            self.create_search_panel()
        )

        # CREATE HORIZONTAL LAYOUT
        heading = QHBoxLayout()

        heading.addWidget(
            create_label(
                "Internship Opportunities",
                "internshipsResultsHeading"
            )
        )

        heading.addStretch()

        self.results_count = create_label(
            "",
            "internshipsResultsCount"
        )

        heading.addWidget(
            self.results_count
        )

        layout.addLayout(heading)

        self.cards_container = QWidget()

        # CREATE GRID LAYOUT
        self.cards_layout = QGridLayout(
            self.cards_container
        )

        # SET LAYOUT MARGINS
        self.cards_layout.setContentsMargins(
            0, 0, 0, 0
        )

        self.cards_layout.setHorizontalSpacing(16)
        self.cards_layout.setVerticalSpacing(16)

        self.cards_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        for column in range(3):
            self.cards_layout.setColumnStretch(
                column, 1
            )

        layout.addWidget(
            self.cards_container
        )

        self.empty_state = (
            self.create_empty_state()
        )

        layout.addWidget(self.empty_state)

        layout.addStretch()


        self.scroll_area.setWidget(content)

        main_layout.addWidget(
            self.scroll_area
        )

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss",
            "internships.qss"
        )

        # CONNECT TEXT CHANGE SIGNAL
        self.search_input.textChanged.connect(
            self.search_internships
        )

        self.display_internships(
            self.internships
        )

    # CREATE SEARCH PANEL
    def create_search_panel(self):
        panel = QFrame()

        panel.setObjectName(
            "internshipsSearchPanel"
        )

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(panel)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            16, 14, 16, 14
        )

        # SET LAYOUT SPACING
        layout.setSpacing(12)

        # CREATE INPUT FIELD
        self.search_input = QLineEdit()

        self.search_input.setObjectName(
            "internshipsSearchInput"
        )

        self.search_input.setPlaceholderText(
            "Search by company, position, or location..."
        )

        self.search_input.setClearButtonEnabled(True)

        clear_button = create_button(
            "Clear",
            "outlineButton",
            self.clear_search
        )

        clear_button.setFixedWidth(90)

        layout.addWidget(
            self.search_input, 1
        )

        layout.addWidget(clear_button)

        return panel

    # CREATE EMPTY STATE
    def create_empty_state(self):
        panel = QFrame()

        panel.setObjectName(
            "internshipsEmptyState"
        )

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(panel)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            30, 35, 30, 35
        )

        # SET LAYOUT SPACING
        layout.setSpacing(12)

        layout.addWidget(
            create_label(
                "No matching internships",
                "emptyTitle",
                Qt.AlignmentFlag.AlignCenter
            )
        )

        layout.addWidget(
            create_label(
                "Try searching for another company, position, or location.",
                "emptyDescription",
                Qt.AlignmentFlag.AlignCenter,
                True
            )
        )

        reset_button = create_button(
            "Show All Internships",
            "primaryButton",
            self.clear_search
        )

        layout.addWidget(
            reset_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        return panel

    # DISPLAY AVAILABLE INTERNSHIPS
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

            self.cards_layout.addWidget(
                card,
                index // 3,
                index % 3
            )

    # SEARCH INTERNSHIPS
    def search_internships(self, text):
        keyword = text.strip().casefold()

        matches = []

        # PROCESS INTERNSHIP LISTINGS
        for internship in self.internships:
            searchable_text = " ".join([
                internship["company"],
                internship["position"],
                internship["location"]
            ]).casefold()

            if keyword in searchable_text:
                matches.append(internship)

        self.display_internships(matches)

    # CLEAR SEARCH
    def clear_search(self):
        self.search_input.clear()

    # RESET SCROLL POSITION
    def reset_scroll(self):
        # UPDATE VALUE
        self.scroll_area.verticalScrollBar().setValue(0)