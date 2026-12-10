from animations import (
    fade_in,
    animate_counter,
    PAGE_DURATION,
    THEME_DURATION
)

import sqlite3

from ui_theme import (
    apply_stylesheets,
    is_dark_mode,
    toggle_theme
)

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap, QRegion
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QScrollArea,
    QStackedWidget,
    QMenu,
    QTableWidget,
    QHeaderView,
    QAbstractItemView,
    QDialog,
    QMessageBox
)

from ui_theme import (
    ASSETS_DIR,
    LOGO_PATH,
    CampusBackground,
    STATUS_COLORS,
    create_label,
    create_button,
    create_separator,
    create_status_dot,
    create_status_label,
    set_window_icon
)

from internships_page import (
    InternshipsPage,
    create_company_logo
)

from applications_page import (
    ApplicationsPage,
    ApplicationDetailsDialog,
    format_date,
    get_student_applications
)

from profile_page import (
    StudentProfileDialog,
    get_student_profile
)

from edit_profile import EditProfileDialog


# PROFILE BUTTON CLASS
class ProfileButton(QFrame):
    clicked = pyqtSignal()

    # INITIALIZE COMPONENT
    def __init__(self):
        super().__init__()

        self.setObjectName("profileContainer")

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus
        )

    # MOUSE RELEASE EVENT
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            # EMIT APPLICATION SIGNAL
            self.clicked.emit()

        super().mouseReleaseEvent(event)

    # KEY PRESS EVENT
    def keyPressEvent(self, event):
        if event.key() in (
            Qt.Key.Key_Return,
            Qt.Key.Key_Enter,
            Qt.Key.Key_Space
        ):
            # EMIT APPLICATION SIGNAL
            self.clicked.emit()
            # ACCEPT DIALOG
            event.accept()
            return

        super().keyPressEvent(event)


# RECENT APPLICATIONS TABLE CLASS
class RecentApplicationsTable(QTableWidget):
    # INITIALIZE COMPONENT
    def __init__(self):
        super().__init__(0, 5)

        self.setObjectName("applicationsTable")

        # SET TABLE HEADERS
        self.setHorizontalHeaderLabels([
            "Company",
            "Position",
            "Date Applied",
            "Status",
            "Actions"
        ])

        self.verticalHeader().hide()

        header = self.horizontalHeader()

        header.setDefaultAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        header.setSectionResizeMode(
            QHeaderView.ResizeMode.Fixed
        )

        header.setMinimumSectionSize(60)
        header.setHighlightSections(False)
        header.setStretchLastSection(False)
        header.setFixedHeight(40)

        self.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.setSelectionMode(
            QAbstractItemView.SelectionMode.NoSelection
        )

        self.setFocusPolicy(
            Qt.FocusPolicy.NoFocus
        )

        self.setShowGrid(False)
        self.setAlternatingRowColors(True)

        self.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

    # RESIZE EVENT
    def resizeEvent(self, event):
        super().resizeEvent(event)

        self.adjust_columns()

    # ADJUST TABLE COLUMNS
    def adjust_columns(self):
        width = self.viewport().width()

        proportions = [
            0.25,
            0.31,
            0.17,
            0.17,
            0.10
        ]

        remaining = width

        for index, proportion in enumerate(proportions):
            if index == 4:
                column_width = remaining

            else:
                column_width = int(
                    width * proportion
                )

                remaining -= column_width

            # ADJUST COLUMN WIDTH
            self.setColumnWidth(
                index,
                max(60, column_width)
            )


# DASHBOARD WINDOW CLASS
class DashboardWindow(QWidget):
    logout_requested = pyqtSignal()

    # INITIALIZE COMPONENT
    def __init__(self, student):
        super().__init__()

        self.student = student

        self.setObjectName("dashboardPage")

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Overview"
        )

        set_window_icon(self)

        # CREATE VERTICAL LAYOUT
        main_layout = QVBoxLayout(self)
        # SET LAYOUT MARGINS
        main_layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
        main_layout.setSpacing(0)

        main_layout.addWidget(
            self.create_header()
        )

        # CREATE PAGE STACK
        self.pages = QStackedWidget()

        self.pages.setObjectName(
            "dashboardPages"
        )

        self.overview_page = self.create_overview_page()

        self.internships_page = InternshipsPage()

        self.applications_page = ApplicationsPage(
            self.student
        )

        self.pages.addWidget(self.overview_page)
        self.pages.addWidget(self.internships_page)
        self.pages.addWidget(self.applications_page)


        main_layout.addWidget(
            self.pages, 1
        )


        # CONNECT BUTTON SIGNAL
        self.overview_button.clicked.connect(
            self.show_overview
        )

        self.internships_button.clicked.connect(
            self.show_internships
        )

        # CONNECT BUTTON SIGNAL
        self.applications_button.clicked.connect(
            self.show_applications
        )

        self.view_all_button.clicked.connect(
            self.show_applications
        )

        # CONNECT BUTTON SIGNAL
        self.explore_button.clicked.connect(
            self.show_internships
        )

        self.applications_page.explore_requested.connect(
            self.show_internships
        )

        # APPLY THEME STYLESHEET
        apply_stylesheets(
            self,
            "dashboard.qss"
        )

        self.show_overview()

    # BUILD NAVIGATION HEADER
    def create_header(self):
        header = QFrame()

        header.setObjectName("dashboardHeader")
        header.setFixedHeight(86)

        # CREATE GRID LAYOUT
        layout = QGridLayout(header)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(28, 0, 28, 0)
        layout.setHorizontalSpacing(0)
        layout.setVerticalSpacing(0)

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 0)
        layout.setColumnStretch(2, 1)

        left = QWidget()
        left.setFixedWidth(290)

        # CREATE HORIZONTAL LAYOUT
        left_layout = QHBoxLayout(left)
        # SET LAYOUT MARGINS
        left_layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
        left_layout.setSpacing(0)

        left_layout.addWidget(
            self.create_brand()
        )

        left_layout.addStretch()

        navigation = QWidget()

        # CREATE HORIZONTAL LAYOUT
        navigation_layout = QHBoxLayout(navigation)

        # SET LAYOUT MARGINS
        navigation_layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        navigation_layout.setSpacing(14)

        # CREATE BUTTON
        self.overview_button = QPushButton(
            "Overview"
        )

        self.internships_button = QPushButton(
            "Internships"
        )

        # CREATE BUTTON
        self.applications_button = QPushButton(
            "Applications"
        )

        self.navigation_buttons = [
            self.overview_button,
            self.internships_button,
            self.applications_button
        ]

        # PROCESS BUTTONS
        for button in self.navigation_buttons:
            button.setObjectName(
                "navigationButton"
            )

            button.setFixedSize(125, 82)

            button.setCursor(
                Qt.CursorShape.PointingHandCursor
            )

            navigation_layout.addWidget(button)

        right = QWidget()
        right.setFixedWidth(290)

        # CREATE HORIZONTAL LAYOUT
        right_layout = QHBoxLayout(right)
        # SET LAYOUT MARGINS
        right_layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
        right_layout.setSpacing(0)

        right_layout.addStretch()

        right_layout.addWidget(
            self.create_profile_button()
        )

        layout.addWidget(
            left,
            0, 0,
            Qt.AlignmentFlag.AlignLeft
            | Qt.AlignmentFlag.AlignVCenter
        )

        layout.addWidget(
            navigation,
            0, 1,
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            right,
            0, 2,
            Qt.AlignmentFlag.AlignRight
            | Qt.AlignmentFlag.AlignVCenter
        )

        return header

    # DISPLAY APPLICATION BRANDING
    def create_brand(self):
        brand = QWidget()

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(brand)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
        layout.setSpacing(10)

        logo = QLabel()
        logo.setFixedSize(68, 68)

        logo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # LOAD IMAGE
        pixmap = QPixmap(str(LOGO_PATH))

        if not pixmap.isNull():
            image = pixmap.toImage()

            if image.hasAlphaChannel():
                alpha = pixmap.mask()

                if not alpha.isNull():
                    region = QRegion(alpha)

                    visible_bounds = region.boundingRect()

                    if not visible_bounds.isEmpty():
                        pixmap = pixmap.copy(
                            visible_bounds
                        )

            logo.setPixmap(
                pixmap.scaled(
                    68,
                    68,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()
        # SET LAYOUT SPACING
        information.setSpacing(3)

        name = QLabel(
            'Intern<span style="color: #D8A900;">'
            'Track</span>'
        )

        name.setObjectName("dashboardBrand")

        college = create_label(
            "COLLEGE OF COMPUTING EDUCATION",
            "brandSubtitle"
        )

        information.addWidget(name)
        information.addWidget(college)

        layout.addWidget(logo)
        layout.addLayout(information)

        return brand

    # BUILD PROFILE MENU
    def create_profile_button(self):
        self.profile_button = ProfileButton()

        self.profile_button.setFixedHeight(58)

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(
            self.profile_button
        )

        # SET LAYOUT MARGINS
        layout.setContentsMargins(9, 5, 9, 5)
        # SET LAYOUT SPACING
        layout.setSpacing(10)

        self.header_avatar = create_label(
            "",
            "studentAvatar",
            Qt.AlignmentFlag.AlignCenter
        )

        self.header_avatar.setFixedSize(42, 42)

        self.header_name = create_label(
            "",
            "headerStudentName"
        )

        self.header_name.setMaximumWidth(170)

        self.header_program = create_label(
            "",
            "headerStudentProgram"
        )

        self.header_program.setMaximumWidth(170)

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()
        # SET LAYOUT SPACING
        information.setSpacing(3)

        information.addWidget(self.header_name)
        information.addWidget(self.header_program)

        chevron = QLabel()
        self.theme_chevron = chevron
        chevron.setFixedSize(16, 16)

        chevron.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # LOAD IMAGE
        pixmap = QPixmap(
            str(
                ASSETS_DIR / (
                    "chevron_dark.svg"
                    if is_dark_mode()
                    else "chevron_down.svg"
                )
            )
        )

        if not pixmap.isNull():
            chevron.setPixmap(
                pixmap.scaled(
                    14,
                    14,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        else:
            chevron.setText("⌄")

        for widget in [
            self.header_avatar,
            self.header_name,
            self.header_program,
            chevron
        ]:
            widget.setAttribute(
                Qt.WidgetAttribute.WA_TransparentForMouseEvents,
                True
            )

        layout.addWidget(self.header_avatar)
        layout.addLayout(information)
        layout.addWidget(chevron)

        self.refresh_profile_header()

        # CREATE MENU
        self.profile_menu = QMenu(self)

        self.profile_menu.setObjectName(
            "studentProfileMenu"
        )

        self.profile_menu.setMinimumWidth(220)

        self.profile_action = self.profile_menu.addAction(
            "My Profile"
        )

        self.edit_profile_action = self.profile_menu.addAction(
            "Edit Profile"
        )

        self.password_action = self.profile_menu.addAction(
            "Change Password"
        )

        # ENABLE COMPONENT
        self.profile_action.setEnabled(True)

        self.edit_profile_action.setEnabled(True)

        # DISABLE COMPONENT
        self.password_action.setEnabled(False)

        # CONNECT MENU ACTION
        self.profile_action.triggered.connect(
            self.show_student_profile
        )

        self.edit_profile_action.triggered.connect(
            self.show_edit_profile
        )

        self.profile_menu.addSeparator()

        self.theme_action = self.profile_menu.addAction(
            "Switch to Light Mode"
            if is_dark_mode()
            else "Switch to Dark Mode"
        )

        # CONNECT MENU ACTION
        self.theme_action.triggered.connect(
            self.switch_theme
        )


        self.profile_menu.addSeparator()

        logout = self.profile_menu.addAction(
            "Logout"
        )

        # CONNECT MENU ACTION
        logout.triggered.connect(
            lambda: self.logout_requested.emit()
        )

        # CONNECT BUTTON SIGNAL
        self.profile_button.clicked.connect(
            self.show_profile_menu
        )

        return self.profile_button

    # SWITCH APPLICATION THEME
    def switch_theme(self):
        toggle_theme()

        fade_in(
            self.pages.currentWidget(),
            THEME_DURATION
        )

        self.theme_action.setText(
            "Switch to Light Mode"
            if is_dark_mode()
            else "Switch to Dark Mode"
        )

        icon_path = ASSETS_DIR / (
            "chevron_dark.svg"
            if is_dark_mode()
            else "chevron_down.svg"
        )

        # LOAD IMAGE
        pixmap = QPixmap(str(icon_path))

        if not pixmap.isNull():
            self.theme_chevron.setPixmap(
                pixmap.scaled(
                    14,
                    14,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        self.update()

    # UPDATE STUDENT INFORMATION
    def refresh_profile_header(self):
        first_name = self.student["first_name"]

        last_name = self.student["last_name"]

        full_name = f"{first_name} {last_name}"

        initials = (
            first_name[:1] + last_name[:1]
        ).upper()

        self.header_avatar.setText(initials)

        self.header_name.setText(full_name)

        self.header_name.setToolTip(full_name)

        self.header_program.setText(
            self.short_program(
                self.student["program"]
            )
        )

        self.header_program.setToolTip(
            self.student["program"]
        )

    # APPLY PROFILE CHANGES
    def apply_profile_changes(self, updated_student):
        self.student.update(updated_student)

        self.applications_page.student = self.student

        window = self.window()

        current_student = getattr(
            window,
            "current_student",
            None
        )

        if isinstance(current_student, dict):
            current_student.update(updated_student)

        self.refresh_profile_header()

    # SHOW STUDENT PROFILE
    def show_student_profile(self):
        dialog = StudentProfileDialog(
            self.student,
            self
        )

        dialog.profile_updated.connect(
            self.apply_profile_changes
        )

        # OPEN MODAL DIALOG
        dialog.exec()

    # SHOW EDIT PROFILE
    def show_edit_profile(self):
        # HANDLE POSSIBLE ERRORS
        try:
            # LOAD STUDENT PROFILE
            student = get_student_profile(
                self.student["id"]
            )

        # HANDLE EXCEPTION
        except sqlite3.Error:
            student = None

        if student is None:
            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Profile Error",
                "Unable to retrieve your student profile."
            )

            return

        dialog = EditProfileDialog(
            student,
            self
        )

        # CHECK DIALOG RESULT
        if dialog.exec() == QDialog.DialogCode.Accepted:
            if dialog.updated_student is not None:
                self.apply_profile_changes(
                    dialog.updated_student
                )

    # SHOW PROFILE MENU
    def show_profile_menu(self):
        position = (
            self.profile_button.rect().bottomRight()
        )

        position.setX(
            position.x()
            - self.profile_menu.sizeHint().width()
            + 1
        )

        position.setY(
            position.y() + 5
        )

        # OPEN MODAL DIALOG
        self.profile_menu.exec(
            self.profile_button.mapToGlobal(
                position
            )
        )

    # SHORT PROGRAM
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

        return programs.get(program, program)

    # BUILD DASHBOARD OVERVIEW
    def create_overview_page(self):
        # CREATE SCROLL AREA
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

        content = CampusBackground()

        # CREATE VERTICAL LAYOUT
        self.overview_layout = QVBoxLayout(content)

        # SET LAYOUT MARGINS
        self.overview_layout.setContentsMargins(
            64, 18, 64, 22
        )

        # SET LAYOUT SPACING
        self.overview_layout.setSpacing(18)

        self.overview_layout.addWidget(
            self.create_welcome_section()
        )

        # CREATE HORIZONTAL LAYOUT
        summary = QHBoxLayout()

        # SET LAYOUT SPACING
        summary.setSpacing(20)

        summary.addWidget(
            self.create_application_overview(),
            1
        )

        summary.addWidget(
            self.create_upcoming_interview(),
            1
        )

        self.overview_layout.addLayout(summary)

        self.overview_layout.addWidget(
            self.create_recent_applications()
        )

        self.overview_layout.addStretch()

        self.scroll_area.setWidget(content)

        return self.scroll_area

    # DISPLAY WELCOME SECTION
    def create_welcome_section(self):
        panel = QFrame()

        panel.setObjectName("welcomeSection")
        panel.setFixedHeight(180)

        # CREATE HORIZONTAL LAYOUT
        outer_layout = QHBoxLayout(panel)

        # SET LAYOUT MARGINS
        outer_layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        outer_layout.setSpacing(0)

        overlay = QFrame()

        overlay.setObjectName("welcomeOverlay")

        overlay.setMaximumWidth(780)

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(overlay)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(24, 10, 24, 10)
        # SET LAYOUT SPACING
        layout.setSpacing(6)

        university = create_label(
            "UNIVERSITY OF MINDANAO",
            "heroUniversity",
            Qt.AlignmentFlag.AlignCenter
        )

        title = QLabel(
            'Welcome, Trojan<span style="color: #F5C518;">'
            '.</span>'
        )

        title.setObjectName("heroTitle")

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        college = create_label(
            "College of Computing Education",
            "heroCollege",
            Qt.AlignmentFlag.AlignCenter
        )

        accent = QFrame()

        accent.setObjectName("headingAccent")
        accent.setFixedSize(48, 4)

        description = create_label(
            "Your internship journey, organized in one place.",
            "heroDescription",
            Qt.AlignmentFlag.AlignCenter,
            True
        )

        layout.addStretch()

        layout.addWidget(university)
        layout.addWidget(title)
        layout.addWidget(college)

        layout.addSpacing(3)

        layout.addWidget(
            accent,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addSpacing(3)

        layout.addWidget(description)

        layout.addStretch()

        outer_layout.addStretch()

        outer_layout.addWidget(overlay, 1)

        outer_layout.addStretch()

        return panel

    # BUILD DASHBOARD SECTION
    def create_section(self, title):
        panel = QFrame()

        panel.setObjectName("dashboardCard")

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(panel)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(
            24, 18, 24, 20
        )

        # SET LAYOUT SPACING
        layout.setSpacing(10)


        layout.addWidget(
            create_label(
                title,
                "sectionTitle"
            )
        )

        layout.addWidget(create_separator())

        return panel, layout

    # BUILD APPLICATION SUMMARY
    def create_application_overview(self):
        panel, layout = self.create_section(
            "Application Overview"
        )

        panel.setFixedHeight(240)

        # CREATE HORIZONTAL LAYOUT
        statistics = QHBoxLayout()

        # SET LAYOUT MARGINS
        statistics.setContentsMargins(
            4, 4, 4, 0
        )

        # SET LAYOUT SPACING
        statistics.setSpacing(20)

        # CREATE VERTICAL LAYOUT
        total_layout = QVBoxLayout()
        total_layout.setSpacing(4)

        total_layout.addStretch()

        total_layout.addWidget(
            create_label(
                "Total Applications",
                "totalHeading"
            )
        )

        self.total_applications = QLabel("00")

        self.total_applications.setObjectName(
            "totalApplications"
        )

        total_layout.addWidget(
            self.total_applications
        )

        total_layout.addStretch()

        statistics.addLayout(
            total_layout, 2
        )

        statistics.addWidget(
            create_separator(True)
        )

        # CREATE VERTICAL LAYOUT
        statuses = QVBoxLayout()

        # SET LAYOUT SPACING
        statuses.setSpacing(5)

        self.status_counts = {}

        statuses.addStretch()

        for status in STATUS_COLORS:
            # CREATE HORIZONTAL LAYOUT
            row = QHBoxLayout()

            # SET LAYOUT SPACING
            row.setSpacing(10)

            dot = create_status_dot(
                status, 10
            )

            name = create_label(
                status,
                "statusLabel"
            )

            count = create_label(
                "0",
                "statusCount",
                Qt.AlignmentFlag.AlignRight
                | Qt.AlignmentFlag.AlignVCenter
            )

            count.setMinimumWidth(24)

            self.status_counts[status] = count

            row.addWidget(
                dot,
                alignment=Qt.AlignmentFlag.AlignVCenter
            )

            row.addWidget(name)
            row.addStretch()
            row.addWidget(count)

            statuses.addLayout(row)

        statuses.addStretch()

        statistics.addLayout(
            statuses, 3
        )

        layout.addLayout(statistics, 1)

        return panel

    # CREATE UPCOMING INTERVIEW
    def create_upcoming_interview(self):
        panel, layout = self.create_section(
            "Up Next"
        )

        panel.setFixedHeight(240)

        # CREATE HORIZONTAL LAYOUT
        content = QHBoxLayout()

        # SET LAYOUT MARGINS
        content.setContentsMargins(
            4, 4, 4, 0
        )

        # SET LAYOUT SPACING
        content.setSpacing(20)

        calendar = QFrame()

        calendar.setObjectName("calendarPanel")
        calendar.setFixedSize(104, 112)

        # CREATE VERTICAL LAYOUT
        calendar_layout = QVBoxLayout(calendar)

        # SET LAYOUT MARGINS
        calendar_layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        calendar_layout.setSpacing(0)

        self.interview_month = create_label(
            "NEXT",
            "calendarMonth",
            Qt.AlignmentFlag.AlignCenter
        )

        self.interview_month.setFixedHeight(35)

        self.interview_day = create_label(
            "–",
            "calendarDay",
            Qt.AlignmentFlag.AlignCenter
        )

        calendar_layout.addWidget(
            self.interview_month
        )

        calendar_layout.addWidget(
            self.interview_day, 1
        )

        content.addWidget(
            calendar,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        content.addWidget(
            create_separator(True)
        )

        # CREATE VERTICAL LAYOUT
        details = QVBoxLayout()
        # SET LAYOUT SPACING
        details.setSpacing(7)

        self.interview_title = create_label(
            "No upcoming interviews",
            "interviewTitle",
            word_wrap=True
        )

        self.interview_description = create_label(
            "Your scheduled interviews will appear here.",
            "interviewDescription",
            word_wrap=True
        )

        details.addStretch()

        details.addWidget(self.interview_title)

        details.addWidget(self.interview_description)

        details.addStretch()

        content.addLayout(details, 1)

        layout.addLayout(content, 1)

        return panel

    # DISPLAY RECENT APPLICATIONS
    def create_recent_applications(self):
        panel = QFrame()

        panel.setObjectName("dashboardCard")

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(panel)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(24, 18, 24, 16)
        # SET LAYOUT SPACING
        layout.setSpacing(12)

        # CREATE HORIZONTAL LAYOUT
        header = QHBoxLayout()

        # CREATE VERTICAL LAYOUT
        information = QVBoxLayout()
        information.setSpacing(5)


        information.addWidget(
            create_label(
                "Recent Applications",
                "sectionTitle"
            )
        )

        self.view_all_button = create_button(
            "View all applications ↗",
            "outlineButton"
        )

        self.view_all_button.setMinimumHeight(35)

        header.addLayout(information)
        header.addStretch()

        header.addWidget(
            self.view_all_button,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        layout.addLayout(header)

        self.applications_table = RecentApplicationsTable()

        layout.addWidget(
            self.applications_table
        )

        self.empty_state = QWidget()

        # CREATE VERTICAL LAYOUT
        empty_layout = QVBoxLayout(
            self.empty_state
        )

        # SET LAYOUT MARGINS
        empty_layout.setContentsMargins(
            10, 12, 10, 12
        )

        # SET LAYOUT SPACING
        empty_layout.setSpacing(8)

        empty_layout.addWidget(
            create_label(
                "No applications yet",
                "emptyTitle",
                Qt.AlignmentFlag.AlignCenter
            )
        )

        empty_layout.addWidget(
            create_label(
                "Explore internships to record your first application.",
                "emptyDescription",
                Qt.AlignmentFlag.AlignCenter,
                True
            )
        )

        self.explore_button = create_button(
            "Explore Internships",
            "primaryButton"
        )

        empty_layout.addWidget(
            self.explore_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(self.empty_state)

        layout.addWidget(create_separator())

        self.recent_count = create_label(
            "Showing 0 recent applications",
            "recordsCaption"
        )

        layout.addWidget(self.recent_count)

        return panel

    # CREATE COMPANY CELL
    def create_company_cell(self, application):
        container = QWidget()

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(container)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(12, 5, 10, 5)
        # SET LAYOUT SPACING
        layout.setSpacing(12)

        logo = create_company_logo(
            application["company"], 40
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

    # CREATE ACTION CELL
    def create_action_cell(self, application):
        container = QWidget()

        # CREATE HORIZONTAL LAYOUT
        layout = QHBoxLayout(container)
        # SET LAYOUT MARGINS
        layout.setContentsMargins(6, 5, 6, 5)

        button = create_button(
            "View",
            "outlineButton"
        )

        button.setMaximumWidth(88)
        button.setMinimumHeight(32)

        # CONNECT BUTTON SIGNAL
        button.clicked.connect(
            lambda checked=False, record=application:
                self.show_application_details(record)
        )

        layout.addStretch()

        layout.addWidget(button)

        layout.addStretch()

        return container

    # SHOW APPLICATION DETAILS
    def show_application_details(self, application):
        dialog = ApplicationDetailsDialog(
            application,
            self
        )

        # OPEN MODAL DIALOG
        dialog.exec()

    # UPDATE APPLICATION STATISTICS
    def refresh_overview(self):
        # HANDLE POSSIBLE ERRORS
        try:
            # LOAD STUDENT APPLICATIONS
            applications = get_student_applications(
                self.student["id"]
            )

        # HANDLE EXCEPTION
        except sqlite3.Error:
            self.total_applications.setText("–")

            for label in self.status_counts.values():
                label.setText("–")

            # SET TABLE ROW COUNT
            self.applications_table.setRowCount(0)
            self.applications_table.setFixedHeight(42)

            self.empty_state.hide()

            self.recent_count.setText(
                "Unable to retrieve application records."
            )

            return

        total = len(applications)

        animate_counter(
            self.total_applications,
            total
        )

        for status, label in self.status_counts.items():
            count = sum(
                record["status"] == status
                for record in applications
            )

            label.setText(str(count))

        recent = applications[:3]

        self.applications_table.clearContents()

        # SET TABLE ROW COUNT
        self.applications_table.setRowCount(
            len(recent)
        )

        for row, application in enumerate(recent):
            # ADD TABLE CELL WIDGET
            self.applications_table.setCellWidget(
                row,
                0,
                self.create_company_cell(application)
            )

            position = create_label(
                application["position"],
                "tableCellText",
                Qt.AlignmentFlag.AlignCenter,
                True
            )

            # ADD TABLE CELL WIDGET
            self.applications_table.setCellWidget(
                row, 1, position
            )

            application_date = create_label(
                format_date(
                    application["application_date"]
                ),
                "tableCellText",
                Qt.AlignmentFlag.AlignCenter
            )

            # ADD TABLE CELL WIDGET
            self.applications_table.setCellWidget(
                row, 2, application_date
            )

            self.applications_table.setCellWidget(
                row,
                3,
                create_status_label(
                    application["status"]
                )
            )

            # ADD TABLE CELL WIDGET
            self.applications_table.setCellWidget(
                row,
                4,
                self.create_action_cell(application)
            )

            self.applications_table.setRowHeight(
                row, 58
            )

        self.applications_table.setFixedHeight(
            42 + len(recent) * 58
        )

        self.applications_table.adjust_columns()

        self.empty_state.setVisible(total == 0)

        if total == 1:
            self.recent_count.setText(
                "Showing 1 recent application"
            )

        else:
            self.recent_count.setText(
                f"Showing {len(recent)} of "
                f"{total} applications"
            )

    # UPDATE ACTIVE NAVIGATION
    def set_active_navigation(self, active_button):
        # PROCESS BUTTONS
        for button in self.navigation_buttons:
            button.setObjectName(
                "activeNavigation"
                if button == active_button
                else "navigationButton"
            )

            button.style().unpolish(button)
            button.style().polish(button)
            button.update()

    # DISPLAY DASHBOARD OVERVIEW
    def show_overview(self):
        # SWITCH ACTIVE PAGE
        self.pages.setCurrentWidget(
            self.overview_page
        )

        fade_in(self.overview_page, PAGE_DURATION)

        self.set_active_navigation(
            self.overview_button
        )

        # SET WINDOW TITLE
        self.window().setWindowTitle(
            "InternTrack | Overview"
        )

        self.refresh_overview()

        # UPDATE VALUE
        self.scroll_area.verticalScrollBar().setValue(0)

        set_window_icon(self.window())

    # DISPLAY INTERNSHIP LISTINGS
    def show_internships(self):
        # SWITCH ACTIVE PAGE
        self.pages.setCurrentWidget(
            self.internships_page
        )

        fade_in(self.internships_page, PAGE_DURATION)

        self.set_active_navigation(
            self.internships_button
        )

        # SET WINDOW TITLE
        self.window().setWindowTitle(
            "InternTrack | Internships"
        )

        self.internships_page.reset_scroll()

    # DISPLAY STUDENT APPLICATIONS
    def show_applications(self):
        # SWITCH ACTIVE PAGE
        self.pages.setCurrentWidget(
            self.applications_page
        )

        fade_in(self.applications_page, PAGE_DURATION)

        self.set_active_navigation(
            self.applications_button
        )

        # SET WINDOW TITLE
        self.window().setWindowTitle(
            "InternTrack | Applications"
        )

        self.applications_page.refresh()

        self.applications_page.reset_scroll()

    # RESIZE EVENT
    def resizeEvent(self, event):
        super().resizeEvent(event)

        if hasattr(self, "overview_layout"):
            margin = min(
                64,
                max(28, int(self.width() * 0.044))
            )

            # SET LAYOUT MARGINS
            self.overview_layout.setContentsMargins(
                margin, 18, margin, 22
            )

    # SHOW EVENT
    def showEvent(self, event):
        super().showEvent(event)

        set_window_icon(self.window())

        if self.pages.currentWidget() == self.overview_page:
            self.refresh_overview()