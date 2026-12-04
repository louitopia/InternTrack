from pathlib import Path

from PyQt6.QtCore import Qt, pyqtSignal, QRectF
from PyQt6.QtGui import (
    QPixmap,
    QPainter,
    QColor,
    QLinearGradient,
    QPainterPath
)
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QScrollArea,
    QTableWidget,
    QHeaderView,
    QAbstractItemView,
    QMenu,
    QStackedWidget
)

from internships_page import InternshipsPage
from applications_page import ApplicationsPage


BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"


class ProfileButton(QFrame):
    clicked = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.setObjectName("profileContainer")

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus
        )

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()

        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event):
        if event.key() in (
            Qt.Key.Key_Return,
            Qt.Key.Key_Enter,
            Qt.Key.Key_Space
        ):
            self.clicked.emit()
            event.accept()
            return

        super().keyPressEvent(event)


class HeroBanner(QWidget):
    def __init__(self):
        super().__init__()

        self.setObjectName("heroBanner")
        self.setFixedHeight(225)

        self.background = QPixmap(
            str(ASSETS_DIR / "um_logo.webp")
        )

        layout = QVBoxLayout(self)

        layout.setContentsMargins(
            40, 25, 40, 25
        )

        layout.setSpacing(8)

        college_layout = QHBoxLayout()
        college_layout.setSpacing(12)

        accent = QFrame()

        accent.setObjectName("heroAccent")
        accent.setFixedSize(5, 24)

        college = QLabel(
            "College of Computing Education"
        )

        college.setObjectName("heroCollege")

        college_layout.addWidget(accent)
        college_layout.addWidget(college)
        college_layout.addStretch()

        title = QLabel(
            'Welcome, <span style="color: #F5C518;">'
            'Trojan.</span>'
        )

        title.setObjectName("heroTitle")

        description = QLabel(
            "Stay organized as you apply, track, "
            "and prepare for internships."
        )

        description.setObjectName(
            "heroDescription"
        )

        description.setWordWrap(True)

        layout.addStretch()
        layout.addLayout(college_layout)
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addStretch()

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        path = QPainterPath()

        path.addRoundedRect(
            QRectF(self.rect()),
            16,
            16
        )

        painter.setClipPath(path)

        painter.fillRect(
            self.rect(),
            QColor("#28231C")
        )

        if not self.background.isNull():
            scaled = self.background.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation
            )

            x = (
                self.width() - scaled.width()
            ) // 2

            y = int(
                (self.height() - scaled.height()) * 0.30
            )

            painter.drawPixmap(x, y, scaled)

        gradient = QLinearGradient(
            0, 0, self.width(), 0
        )

        gradient.setColorAt(
            0.0, QColor(12, 10, 7, 235)
        )

        gradient.setColorAt(
            0.35, QColor(20, 15, 10, 175)
        )

        gradient.setColorAt(
            0.65, QColor(20, 15, 10, 55)
        )

        gradient.setColorAt(
            1.0, QColor(0, 0, 0, 10)
        )

        painter.fillRect(
            self.rect(), gradient
        )

        painter.end()


class DashboardWindow(QWidget):
    logout_requested = pyqtSignal()

    def __init__(self, student):
        super().__init__()

        self.student = student

        self.setObjectName(
            "dashboardPage"
        )

        self.setWindowTitle(
            "InternTrack | Overview"
        )

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            0, 0, 0, 0
        )

        main_layout.setSpacing(0)

        main_layout.addWidget(
            self.create_header()
        )

        self.pages = QStackedWidget()

        self.pages.setObjectName(
            "dashboardPages"
        )

        self.overview_page = (
            self.create_overview_page()
        )

        self.internships_page = (
            InternshipsPage()
        )

        self.applications_page = (
            ApplicationsPage(self.student)
        )

        self.pages.addWidget(
            self.overview_page
        )

        self.pages.addWidget(
            self.internships_page
        )

        self.pages.addWidget(
            self.applications_page
        )

        main_layout.addWidget(
            self.pages, 1
        )

        self.overview_button.clicked.connect(
            self.show_overview
        )

        self.internships_button.clicked.connect(
            self.show_internships
        )

        self.applications_button.clicked.connect(
            self.show_applications
        )

        self.explore_button.clicked.connect(
            self.show_internships
        )

        self.view_all_button.clicked.connect(
            self.show_applications
        )

        self.applications_page.explore_requested.connect(
            self.show_internships
        )

        with open(
            BASE_DIR / "dashboard.qss",
            "r",
            encoding="utf-8"
        ) as file:
            self.setStyleSheet(file.read())

        self.show_overview()

    def create_overview_page(self):
        self.scroll_area = QScrollArea()

        self.scroll_area.setObjectName(
            "dashboardScroll"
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
            "dashboardContent"
        )

        content_layout = QVBoxLayout(content)

        content_layout.setContentsMargins(
            25, 22, 25, 20
        )

        content_layout.setSpacing(22)

        self.hero_banner = HeroBanner()

        content_layout.addWidget(
            self.hero_banner
        )

        summary_layout = QHBoxLayout()
        summary_layout.setSpacing(20)

        summary_layout.addWidget(
            self.create_application_overview(), 1
        )

        summary_layout.addWidget(
            self.create_upcoming_interview(), 1
        )

        content_layout.addLayout(
            summary_layout
        )

        content_layout.addWidget(
            self.create_recent_applications()
        )

        content_layout.addStretch()

        footer = QLabel(
            "InternTrack © 2026 · Bingil's CS26 Project"
        )

        footer.setObjectName(
            "dashboardFooter"
        )

        footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        content_layout.addWidget(footer)

        self.scroll_area.setWidget(content)

        return self.scroll_area

    def showEvent(self, event):
        super().showEvent(event)

        if self.pages.currentWidget() == self.overview_page:
            self.scroll_area.verticalScrollBar().setValue(0)

    def set_active_navigation(self, active_button):
        buttons = [
            self.overview_button,
            self.internships_button,
            self.applications_button
        ]

        for button in buttons:
            if button == active_button:
                button.setObjectName(
                    "activeNavigation"
                )

            else:
                button.setObjectName(
                    "navigationButton"
                )

            button.style().unpolish(button)
            button.style().polish(button)
            button.update()

    def show_overview(self):
        self.pages.setCurrentWidget(
            self.overview_page
        )

        self.set_active_navigation(
            self.overview_button
        )

        self.window().setWindowTitle(
            "InternTrack | Overview"
        )

        self.scroll_area.verticalScrollBar().setValue(0)

    def show_internships(self):
        self.pages.setCurrentWidget(
            self.internships_page
        )

        self.set_active_navigation(
            self.internships_button
        )

        self.window().setWindowTitle(
            "InternTrack | Internships"
        )

        self.internships_page.reset_scroll()

    def show_applications(self):
        self.pages.setCurrentWidget(
            self.applications_page
        )

        self.set_active_navigation(
            self.applications_button
        )

        self.window().setWindowTitle(
            "InternTrack | Applications"
        )

        self.applications_page.refresh()

        self.applications_page.reset_scroll()

    def create_header(self):
        header = QFrame()

        header.setObjectName(
            "dashboardHeader"
        )

        header.setFixedHeight(76)

        layout = QHBoxLayout(header)

        layout.setContentsMargins(
            30, 10, 30, 10
        )

        layout.setSpacing(18)

        brand = QLabel(
            'Intern<span style="color: #F5C518;">'
            'Track.</span>'
        )

        brand.setObjectName(
            "dashboardBrand"
        )

        separator = QFrame()

        separator.setObjectName(
            "headerSeparator"
        )

        separator.setFixedSize(1, 32)

        layout.addWidget(brand)
        layout.addWidget(separator)

        self.overview_button = QPushButton(
            "⌂  Overview"
        )

        self.overview_button.setObjectName(
            "activeNavigation"
        )

        self.internships_button = QPushButton(
            "▣  Internships"
        )

        self.internships_button.setObjectName(
            "navigationButton"
        )

        self.applications_button = QPushButton(
            "▤  Applications"
        )

        self.applications_button.setObjectName(
            "navigationButton"
        )

        for button in [
            self.overview_button,
            self.internships_button,
            self.applications_button
        ]:
            button.setCursor(
                Qt.CursorShape.PointingHandCursor
            )

            layout.addWidget(button)

        layout.addStretch()

        profile_separator = QFrame()

        profile_separator.setObjectName(
            "headerSeparator"
        )

        profile_separator.setFixedSize(1, 32)

        layout.addWidget(
            profile_separator
        )

        layout.addWidget(
            self.create_profile_button()
        )

        return header

    def create_profile_button(self):
        self.profile_button = ProfileButton()

        self.profile_button.setFixedHeight(56)

        profile_layout = QHBoxLayout(
            self.profile_button
        )

        profile_layout.setContentsMargins(
            10, 6, 12, 6
        )

        profile_layout.setSpacing(10)

        first_name = self.student["first_name"]
        last_name = self.student["last_name"]

        initials = (
            first_name[:1] + last_name[:1]
        ).upper()

        avatar = QLabel(initials)

        avatar.setObjectName(
            "studentAvatar"
        )

        avatar.setFixedSize(40, 40)

        avatar.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        student_info = QVBoxLayout()

        student_info.setContentsMargins(
            0, 0, 0, 0
        )

        student_info.setSpacing(2)

        student_name = QLabel(
            f"{first_name} {last_name}"
        )

        student_name.setObjectName(
            "headerStudentName"
        )

        student_name.setTextFormat(
            Qt.TextFormat.PlainText
        )

        student_program = QLabel(
            self.short_program(
                self.student["program"]
            )
        )

        student_program.setObjectName(
            "headerStudentProgram"
        )

        student_program.setTextFormat(
            Qt.TextFormat.PlainText
        )

        student_name.setMaximumWidth(175)

        student_program.setMaximumWidth(175)

        student_name.setToolTip(
            f"{first_name} {last_name}"
        )

        student_program.setToolTip(
            self.student["program"]
        )

        student_info.addWidget(
            student_name
        )

        student_info.addWidget(
            student_program
        )

        chevron = QLabel()

        chevron.setObjectName(
            "profileChevron"
        )

        chevron.setFixedSize(18, 18)

        pixmap = QPixmap(
            str(
                ASSETS_DIR /
                "profile_chevron.svg"
            )
        )

        if not pixmap.isNull():
            chevron.setPixmap(
                pixmap.scaled(
                    16,
                    16,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        else:
            chevron.setText("⌄")

            chevron.setStyleSheet(
                "color: #FFFFFF;"
            )

        chevron.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        for widget in [
            avatar,
            student_name,
            student_program,
            chevron
        ]:
            widget.setAttribute(
                Qt.WidgetAttribute.WA_TransparentForMouseEvents,
                True
            )

        profile_layout.addWidget(
            avatar,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        profile_layout.addLayout(
            student_info
        )

        profile_layout.addSpacing(5)

        profile_layout.addWidget(
            chevron,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        self.profile_menu = QMenu(self)

        self.profile_menu.setObjectName(
            "studentProfileMenu"
        )

        self.profile_menu.setMinimumWidth(215)

        self.profile_action = (
            self.profile_menu.addAction(
                "My Profile"
            )
        )

        self.edit_profile_action = (
            self.profile_menu.addAction(
                "Edit Profile"
            )
        )

        self.password_action = (
            self.profile_menu.addAction(
                "Change Password"
            )
        )

        self.profile_action.setEnabled(False)

        self.edit_profile_action.setEnabled(False)

        self.password_action.setEnabled(False)

        self.profile_menu.addSeparator()

        logout_action = self.profile_menu.addAction(
            "Logout"
        )

        logout_action.triggered.connect(
            lambda: self.logout_requested.emit()
        )

        self.profile_button.clicked.connect(
            self.show_profile_menu
        )

        return self.profile_button

    def show_profile_menu(self):
        self.profile_menu.setMinimumWidth(
            max(215, self.profile_button.width())
        )

        position = (
            self.profile_button.rect().bottomRight()
        )

        position.setX(
            position.x()
            - self.profile_menu.sizeHint().width()
            + 1
        )

        position.setY(
            position.y() + 8
        )

        self.profile_menu.exec(
            self.profile_button.mapToGlobal(
                position
            )
        )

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

        return programs.get(
            program, program
        )

    def create_section_heading(
        self,
        symbol,
        title,
        description
    ):
        layout = QHBoxLayout()
        layout.setSpacing(14)

        icon = QLabel(symbol)

        icon.setObjectName(
            "sectionIcon"
        )

        icon.setFixedSize(48, 48)

        icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        text_layout = QVBoxLayout()

        text_layout.setSpacing(3)

        heading = QLabel(title)

        heading.setObjectName(
            "sectionTitle"
        )

        subtitle = QLabel(description)

        subtitle.setObjectName(
            "sectionDescription"
        )

        subtitle.setWordWrap(True)

        text_layout.addWidget(heading)
        text_layout.addWidget(subtitle)

        layout.addWidget(icon)

        layout.addLayout(
            text_layout, 1
        )

        return layout

    def create_application_overview(self):
        panel = QFrame()

        panel.setObjectName(
            "dashboardCard"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            20, 18, 20, 20
        )

        layout.setSpacing(20)

        heading = self.create_section_heading(
            "▱",
            "Application Overview",
            "Your internship applications at a glance."
        )

        layout.addLayout(heading)

        statistics_layout = QHBoxLayout()
        statistics_layout.setSpacing(15)

        total_panel = QFrame()

        total_panel.setObjectName(
            "totalPanel"
        )

        total_panel.setMinimumHeight(165)

        total_layout = QVBoxLayout(
            total_panel
        )

        total_layout.setContentsMargins(
            22, 20, 22, 20
        )

        total_layout.setSpacing(6)

        total_heading = QLabel(
            "Total Applications"
        )

        total_heading.setObjectName(
            "totalHeading"
        )

        self.total_applications = QLabel("0")

        self.total_applications.setObjectName(
            "totalApplications"
        )

        total_layout.addWidget(
            total_heading
        )

        total_layout.addWidget(
            self.total_applications
        )

        total_layout.addStretch()

        status_panel = QFrame()

        status_panel.setObjectName(
            "statusPanel"
        )

        status_layout = QVBoxLayout(
            status_panel
        )

        status_layout.setContentsMargins(
            12, 10, 12, 10
        )

        status_layout.setSpacing(5)

        statuses = [
            ("Pending", "#D9A51C"),
            ("Under Review", "#DA8D20"),
            ("Interview Scheduled", "#4385CA"),
            ("Accepted", "#369B5D"),
            ("Rejected", "#CF5260")
        ]

        self.status_counts = {}

        for index, (status, color) in enumerate(statuses):
            row = QHBoxLayout()

            row.setSpacing(8)

            dot = QLabel("●")

            dot.setStyleSheet(
                f"color: {color}; font-size: 15px;"
            )

            label = QLabel(status)

            label.setObjectName(
                "statusLabel"
            )

            count = QLabel("0")

            count.setObjectName(
                "statusCount"
            )

            self.status_counts[status] = count

            row.addWidget(dot)
            row.addWidget(label)
            row.addStretch()
            row.addWidget(count)

            status_layout.addLayout(row)

            if index < len(statuses) - 1:
                separator = QFrame()

                separator.setObjectName(
                    "statusSeparator"
                )

                separator.setFixedHeight(1)

                status_layout.addWidget(
                    separator
                )

        statistics_layout.addWidget(
            total_panel, 4
        )

        statistics_layout.addWidget(
            status_panel, 5
        )

        layout.addLayout(
            statistics_layout, 1
        )

        return panel

    def create_upcoming_interview(self):
        panel = QFrame()

        panel.setObjectName(
            "dashboardCard"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            20, 18, 20, 20
        )

        layout.setSpacing(20)

        heading = self.create_section_heading(
            "▦",
            "Up Next",
            "Your upcoming interview or action."
        )

        layout.addLayout(heading)

        interview_panel = QFrame()

        interview_panel.setObjectName(
            "interviewPanel"
        )

        interview_panel.setMinimumHeight(165)

        interview_layout = QHBoxLayout(
            interview_panel
        )

        interview_layout.setContentsMargins(
            20, 20, 20, 20
        )

        interview_layout.setSpacing(18)

        calendar_panel = QFrame()

        calendar_panel.setObjectName(
            "calendarPanel"
        )

        calendar_panel.setFixedSize(82, 88)

        calendar_layout = QVBoxLayout(
            calendar_panel
        )

        calendar_layout.setContentsMargins(
            5, 10, 5, 10
        )

        calendar_layout.setSpacing(4)

        self.interview_month = QLabel("NEXT")

        self.interview_month.setObjectName(
            "calendarMonth"
        )

        self.interview_month.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.interview_day = QLabel("–")

        self.interview_day.setObjectName(
            "calendarDay"
        )

        self.interview_day.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        calendar_layout.addWidget(
            self.interview_month
        )

        calendar_layout.addWidget(
            self.interview_day
        )

        details_layout = QVBoxLayout()

        details_layout.setSpacing(8)

        self.interview_title = QLabel(
            "No upcoming interviews"
        )

        self.interview_title.setObjectName(
            "interviewTitle"
        )

        self.interview_title.setWordWrap(True)

        self.interview_description = QLabel(
            "Your scheduled interviews will appear here "
            "once you start tracking applications."
        )

        self.interview_description.setObjectName(
            "interviewDescription"
        )

        self.interview_description.setWordWrap(True)

        self.interview_details_button = QPushButton(
            "View Details  ›"
        )

        self.interview_details_button.setObjectName(
            "outlineButton"
        )

        self.interview_details_button.setEnabled(False)

        details_layout.addStretch()

        details_layout.addWidget(
            self.interview_title
        )

        details_layout.addWidget(
            self.interview_description
        )

        details_layout.addStretch()

        interview_layout.addWidget(
            calendar_panel
        )

        interview_layout.addLayout(
            details_layout, 1
        )

        layout.addWidget(
            interview_panel, 1
        )

        return panel

    def create_recent_applications(self):
        panel = QFrame()

        panel.setObjectName(
            "dashboardCard"
        )

        layout = QVBoxLayout(panel)

        layout.setContentsMargins(
            20, 18, 20, 20
        )

        layout.setSpacing(20)

        heading_layout = QHBoxLayout()

        heading = self.create_section_heading(
            "▤",
            "Recent Applications",
            "Your latest internship applications "
            "and their current status."
        )

        self.view_all_button = QPushButton(
            "View All Applications  ›"
        )

        self.view_all_button.setObjectName(
            "outlineButton"
        )

        self.view_all_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        heading_layout.addLayout(
            heading, 1
        )

        heading_layout.addWidget(
            self.view_all_button
        )

        layout.addLayout(
            heading_layout
        )

        self.applications_table = QTableWidget(
            0, 5
        )

        self.applications_table.setObjectName(
            "applicationsTable"
        )

        self.applications_table.setHorizontalHeaderLabels([
            "Company",
            "Position",
            "Date Applied",
            "Status",
            "Actions"
        ])

        self.applications_table.verticalHeader().hide()

        header = self.applications_table.horizontalHeader()

        header.setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            4,
            QHeaderView.ResizeMode.Fixed
        )

        self.applications_table.setColumnWidth(
            4, 100
        )

        header.setHighlightSections(False)
        header.setFixedHeight(44)

        self.applications_table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.applications_table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.applications_table.setShowGrid(False)

        self.applications_table.setFixedHeight(45)

        self.applications_table.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.applications_table.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        layout.addWidget(
            self.applications_table
        )

        self.empty_state = QWidget()

        self.empty_state.setObjectName(
            "emptyState"
        )

        empty_layout = QVBoxLayout(
            self.empty_state
        )

        empty_layout.setContentsMargins(
            15, 10, 15, 25
        )

        empty_layout.setSpacing(8)

        empty_icon = QLabel("▱")

        empty_icon.setObjectName(
            "emptyIcon"
        )

        empty_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        empty_title = QLabel(
            "Application records"
        )

        empty_title.setObjectName(
            "emptyTitle"
        )

        empty_title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        empty_description = QLabel(
            "Visit My Applications to view your saved records."
        )

        empty_description.setObjectName(
            "emptyDescription"
        )

        empty_description.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        empty_description.setWordWrap(True)

        self.explore_button = QPushButton(
            "Explore Internships  ›"
        )

        self.explore_button.setObjectName(
            "outlineButton"
        )

        self.explore_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        empty_layout.addWidget(empty_icon)

        empty_layout.addWidget(empty_title)

        empty_layout.addWidget(
            empty_description
        )

        empty_layout.addSpacing(5)

        empty_layout.addWidget(
            self.explore_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            self.empty_state
        )

        return panel