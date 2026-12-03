import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("InternTrack | Login")
        self.resize(1280, 800)

        self.title = QLabel("Welcome back!")

        self.email_label = QLabel("University Email")
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText(
            "student@umindanao.edu.ph"
        )

        self.password_label = QLabel("Password")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.login_button = QPushButton("Login")
        self.register_button = QPushButton("Create an account")

        self.login_button.clicked.connect(self.login)

        layout = QVBoxLayout()

        layout.addWidget(self.title)
        layout.addWidget(self.email_label)
        layout.addWidget(self.email_input)
        layout.addWidget(self.password_label)
        layout.addWidget(self.password_input)
        layout.addWidget(self.login_button)
        layout.addWidget(QLabel("Don't have an account?"))
        layout.addWidget(self.register_button)

        self.setLayout(layout)

    def login(self):
        email = self.email_input.text().strip()
        password = self.password_input.text()

        if not email or not password:
            QMessageBox.warning(
                self,
                "Login Failed",
                "Please complete all fields."
            )
            return

        QMessageBox.information(
            self,
            "Login",
            "Authentication is not yet implemented."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())