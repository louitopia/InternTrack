import sys

from PyQt6.QtWidgets import QApplication, QStackedWidget

from login import LoginWindow
from register import RegisterWindow
from database import initialize_database


class InternTrack(QStackedWidget):
    def __init__(self):
        super().__init__()

        self.resize(1280, 800)
        self.setMinimumSize(1100, 650)

        self.login_page = LoginWindow()
        self.register_page = RegisterWindow()

        self.addWidget(self.login_page)
        self.addWidget(self.register_page)

        self.login_page.register_button.clicked.connect(
            self.show_register
        )

        self.register_page.login_button.clicked.connect(
            self.show_login
        )

        self.show_login()

    def show_login(self):
        self.setWindowTitle("InternTrack | Login")
        self.setCurrentWidget(self.login_page)

    def show_register(self):
        self.setWindowTitle("InternTrack | Registration")
        self.setCurrentWidget(self.register_page)


if __name__ == "__main__":
    initialize_database()

    app = QApplication(sys.argv)

    window = InternTrack()
    window.show()

    sys.exit(app.exec())