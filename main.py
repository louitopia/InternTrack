from dialog_theme import install_dialog_theme

from PyQt6.QtCore import QTimer
from loading_screen import LoadingScreen

from animations import (
    install_animations,
    fade_in,
    AUTH_DURATION
)

import sys

from PyQt6.QtWidgets import (
    QApplication,
    QStackedWidget,
    QMessageBox
)

from login import LoginWindow
from register import RegisterWindow
from dashboard import DashboardWindow
from database import initialize_database

from ui_theme import (
    set_window_icon,
    initialize_theme
)


# INTERN TRACK CLASS
class InternTrack(QStackedWidget):
    # INITIALIZE COMPONENT
    def __init__(self):
        super().__init__()

        initialize_theme()
        install_animations()
        install_dialog_theme()

        self.resize(1280, 800)

        # SET MINIMUM WINDOW SIZE
        self.setMinimumSize(1100, 650)

        set_window_icon(self)

        self.current_student = None

        self.dashboard_page = None

        self.login_page = LoginWindow()

        self.register_page = RegisterWindow()

        self.addWidget(
            self.login_page
        )

        self.addWidget(
            self.register_page
        )

        # CONNECT BUTTON SIGNAL
        self.login_page.register_button.clicked.connect(
            self.show_register
        )

        self.register_page.login_button.clicked.connect(
            self.show_login
        )

        self.login_page.login_successful.connect(
            self.show_dashboard
        )

        self.show_login()

    # DISPLAY LOGIN PAGE
    def show_login(self):
        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Login"
        )

        # SWITCH ACTIVE PAGE
        self.setCurrentWidget(
            self.login_page
        )

        fade_in(self.login_page, AUTH_DURATION)

    # DISPLAY REGISTRATION PAGE
    def show_register(self):
        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Registration"
        )

        # SWITCH ACTIVE PAGE
        self.setCurrentWidget(
            self.register_page
        )

        fade_in(self.register_page, AUTH_DURATION)


    # DISPLAY LOADING SCREEN
    def show_dashboard(self, student):
        if getattr(self, "_loading", False):
            return

        self._loading = True

        if not hasattr(self, "loading_page"):
            self.loading_page = LoadingScreen()

            self.addWidget(
                self.loading_page
            )

        self.loading_page.reset()

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Loading"
        )

        # SWITCH ACTIVE PAGE
        self.setCurrentWidget(
            self.loading_page
        )

        # SCHEDULE DELAYED ACTION
        QTimer.singleShot(
            1500,
            lambda: self.prepare_workspace(student)
        )

    # PREPARE STUDENT WORKSPACE
    def prepare_workspace(self, student):
        self.loading_page.set_status(
            "Initializing student workspace..."
        )

        # HANDLE POSSIBLE ERRORS
        try:
            self.open_dashboard(student)

            self.loading_page.complete()

        # HANDLE EXCEPTION
        except Exception as error:
            self.current_student = None

            self.login_page.current_student = None

            if self.dashboard_page is not None:
                self.removeWidget(
                    self.dashboard_page
                )

                self.dashboard_page.deleteLater()

                self.dashboard_page = None

            self.show_login()

            # DISPLAY WARNING MESSAGE
            QMessageBox.warning(
                self,
                "Workspace Error",
                "Unable to initialize your workspace. "
                "Please try again."
            )

            print(
                f"Workspace initialization error: {error}"
            )

        finally:
            self._loading = False

    # OPEN STUDENT DASHBOARD
    def open_dashboard(self, student):
        self.current_student = student

        if self.dashboard_page is not None:
            self.removeWidget(
                self.dashboard_page
            )

            self.dashboard_page.deleteLater()

        self.dashboard_page = DashboardWindow(
            student
        )

        self.dashboard_page.logout_requested.connect(
            self.logout
        )

        self.addWidget(
            self.dashboard_page
        )

        # SWITCH ACTIVE PAGE
        self.setCurrentWidget(
            self.dashboard_page
        )

        # SET WINDOW TITLE
        self.setWindowTitle(
            "InternTrack | Overview"
        )

        if not self.isMaximized():
            screen = self.screen()

            available = screen.availableGeometry()

            width = min(
                1440,
                available.width() - 30
            )

            height = min(
                900,
                available.height() - 50
            )

            self.resize(
                max(1100, width),
                max(650, height)
            )

            frame = self.frameGeometry()

            frame.moveCenter(
                available.center()
            )

            self.move(
                frame.topLeft()
            )

        set_window_icon(self)

    # HANDLE STUDENT LOGOUT
    def logout(self):
        # REQUEST USER CONFIRMATION
        reply = QMessageBox.question(
            self,
            "Logout",
            "Are you sure you want to log out?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        # CHECK USER CONFIRMATION
        if reply != QMessageBox.StandardButton.Yes:
            return

        self.current_student = None

        self.login_page.current_student = None

        self.login_page.email_input.clear()

        self.login_page.password_input.clear()

        self.login_page.show_password.setChecked(
            False
        )

        self.register_page.clear_fields()

        self.show_login()

        if self.dashboard_page is not None:
            self.removeWidget(
                self.dashboard_page
            )

            self.dashboard_page.deleteLater()

            self.dashboard_page = None


# START APPLICATION
if __name__ == "__main__":
    initialize_database()

    app = QApplication(sys.argv)

    set_window_icon(app)

    window = InternTrack()

    window.show()

    # OPEN MODAL DIALOG
    sys.exit(app.exec())