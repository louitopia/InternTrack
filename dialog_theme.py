from PyQt6.QtCore import Qt, QRectF
from PyQt6.QtGui import QColor, QPainter, QPen, QPainterPath
from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QLabel,
    QPushButton,
    QFrame,
    QWidget,
    QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
    QSizePolicy
)

from ui_theme import is_dark_mode


StandardButton = QMessageBox.StandardButton

_installed = False

_original_methods = {
    "information": QMessageBox.information,
    "warning": QMessageBox.warning,
    "critical": QMessageBox.critical,
    "question": QMessageBox.question
}


# DIALOG ICON CLASS
class DialogIcon(QWidget):

    # INITIALIZE COMPONENT
    def __init__(self, kind):
        super().__init__()

        self.kind = kind
        self.setFixedSize(64, 64)

        self.colors = {
            "success": "#19A86B",
            "error": "#DC4149",
            "warning": "#D8AD18",
            "confirmation": "#D8AD18",
            "information": "#2583D8"
        }

    # DRAW CUSTOM DIALOG ICON
    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        color = QColor(
            self.colors.get(
                self.kind,
                "#D8AD18"
            )
        )

        background = QColor(color)
        background.setAlpha(28)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(background)

        painter.drawEllipse(
            QRectF(1, 1, 62, 62)
        )

        pen = QPen(color, 2.5)

        pen.setCapStyle(
            Qt.PenCapStyle.RoundCap
        )

        pen.setJoinStyle(
            Qt.PenJoinStyle.RoundJoin
        )

        painter.setPen(pen)

        painter.setBrush(
            Qt.BrushStyle.NoBrush
        )

        if self.kind == "success":
            painter.drawEllipse(
                QRectF(16, 16, 32, 32)
            )

            path = QPainterPath()

            path.moveTo(23, 32)
            path.lineTo(29, 38)
            path.lineTo(41, 26)

            painter.drawPath(path)

        elif self.kind == "error":
            painter.drawEllipse(
                QRectF(16, 16, 32, 32)
            )

            painter.drawLine(26, 26, 38, 38)
            painter.drawLine(38, 26, 26, 38)

        elif self.kind == "warning":
            path = QPainterPath()

            path.moveTo(32, 17)
            path.lineTo(49, 46)
            path.lineTo(15, 46)
            path.closeSubpath()

            painter.drawPath(path)

            painter.drawLine(32, 27, 32, 35)
            painter.drawPoint(32, 40)

        elif self.kind == "confirmation":
            painter.drawEllipse(
                QRectF(16, 16, 32, 32)
            )

            path = QPainterPath()

            path.moveTo(26, 27)

            path.cubicTo(
                26, 19,
                42, 21,
                38, 29
            )

            path.cubicTo(
                37, 32,
                32, 32,
                32, 36
            )

            painter.drawPath(path)
            painter.drawPoint(32, 41)

        else:
            painter.drawEllipse(
                QRectF(16, 16, 32, 32)
            )

            painter.drawPoint(32, 24)
            painter.drawLine(32, 30, 32, 40)

        painter.end()


# INTERN TRACK DIALOG CLASS
class InternTrackDialog(QDialog):

    BUTTON_LABELS = {
        StandardButton.Ok: "OK",
        StandardButton.Yes: "Yes",
        StandardButton.No: "No",
        StandardButton.Cancel: "Cancel",
        StandardButton.Close: "Close",
        StandardButton.Retry: "Retry",
        StandardButton.Abort: "Abort",
        StandardButton.Ignore: "Ignore",
        StandardButton.Save: "Save",
        StandardButton.Discard: "Discard"
    }

    BUTTON_ORDER = [
        StandardButton.Cancel,
        StandardButton.No,
        StandardButton.Close,
        StandardButton.Abort,
        StandardButton.Discard,
        StandardButton.Ignore,
        StandardButton.Retry,
        StandardButton.Save,
        StandardButton.Yes,
        StandardButton.Ok
    ]

    # INITIALIZE COMPONENT
    def __init__(
        self,
        parent,
        title,
        message,
        kind,
        buttons,
        default_button
    ):
        super().__init__(parent)

        self.kind = kind
        self.title_text = str(title)
        self.standard_buttons = buttons
        self.default_button = default_button

        self.selected_button = (
            StandardButton.NoButton
        )

        self.button_widgets = {}

        self.setObjectName("internTrackDialog")

        # SET WINDOW TITLE
        self.setWindowTitle(str(title))

        self.setWindowFlags(
            Qt.WindowType.Dialog
            | Qt.WindowType.FramelessWindowHint
        )

        self.setModal(True)

        self.setFixedWidth(420)

        self.build_interface(
            str(title),
            str(message)
        )

        self.apply_theme()

        self.ensurePolished()

        self.update_content_height()

        self.configure_default_button()

    # BUILD CUSTOM DIALOG
    def build_interface(self, title, message):

        center = Qt.AlignmentFlag.AlignCenter

        # CREATE VERTICAL LAYOUT
        layout = QVBoxLayout(self)

        # SET LAYOUT MARGINS
        layout.setContentsMargins(0, 0, 0, 0)
        # SET LAYOUT SPACING
        layout.setSpacing(0)

        accent = QFrame()

        accent.setObjectName("dialogAccent")
        accent.setFixedHeight(3)

        layout.addWidget(accent)

        body = QWidget()

        # CREATE VERTICAL LAYOUT
        self.body_layout = QVBoxLayout(body)

        # SET LAYOUT MARGINS
        self.body_layout.setContentsMargins(
            26, 16, 26, 26
        )

        # SET LAYOUT SPACING
        self.body_layout.setSpacing(12)

        # CREATE HORIZONTAL LAYOUT
        header = QHBoxLayout()

        # SET LAYOUT MARGINS
        header.setContentsMargins(0, 0, 0, 0)
        header.setSpacing(0)

        placeholder = QWidget()
        placeholder.setFixedSize(30, 30)

        brand_color = (
            "#F5C518"
            if is_dark_mode()
            else "#D8A900"
        )

        brand = QLabel(
            "Intern"
            f'<span style="color: {brand_color};">'
            "Track</span>"
        )

        brand.setObjectName("dialogBrand")

        brand.setTextFormat(
            Qt.TextFormat.RichText
        )

        brand.setAlignment(center)

        # CREATE BUTTON
        close_button = QPushButton("×")

        close_button.setObjectName(
            "dialogCloseButton"
        )

        close_button.setFixedSize(30, 30)

        close_button.setAutoDefault(False)

        close_button.setAccessibleName(
            "Close dialog"
        )

        close_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # CONNECT BUTTON SIGNAL
        close_button.clicked.connect(
            self.reject
        )

        header.addWidget(placeholder)
        header.addWidget(brand, 1)
        header.addWidget(close_button)

        self.body_layout.addLayout(header)

        separator = QFrame()

        separator.setObjectName(
            "dialogSeparator"
        )

        separator.setFixedHeight(1)

        self.body_layout.addWidget(separator)

        self.body_layout.addSpacing(6)

        icon = DialogIcon(self.kind)

        self.body_layout.addWidget(
            icon,
            alignment=center
        )

        self.title_label = QLabel(title)

        self.title_label.setObjectName(
            "dialogTitle"
        )

        self.title_label.setTextFormat(
            Qt.TextFormat.PlainText
        )

        self.title_label.setAlignment(center)

        self.title_label.setWordWrap(True)

        self.title_label.setSizePolicy(
            QSizePolicy.Policy.Preferred,
            QSizePolicy.Policy.Minimum
        )

        self.title_label.setMinimumHeight(30)

        self.body_layout.addWidget(
            self.title_label
        )

        self.message_label = QLabel(message)

        self.message_label.setObjectName(
            "dialogMessage"
        )

        self.message_label.setTextFormat(
            Qt.TextFormat.PlainText
        )

        self.message_label.setAlignment(center)

        self.message_label.setWordWrap(True)

        self.message_label.setFixedWidth(340)

        self.message_label.setMinimumHeight(44)

        self.message_label.setSizePolicy(
            QSizePolicy.Policy.Fixed,
            QSizePolicy.Policy.Minimum
        )

        self.body_layout.addWidget(
            self.message_label,
            alignment=Qt.AlignmentFlag.AlignHCenter
        )

        self.body_layout.addSpacing(8)

        # CREATE HORIZONTAL LAYOUT
        button_layout = QHBoxLayout()

        # SET LAYOUT MARGINS
        button_layout.setContentsMargins(
            0, 0, 0, 0
        )

        # SET LAYOUT SPACING
        button_layout.setSpacing(12)

        button_layout.setAlignment(center)

        visible_buttons = [
            standard
            for standard in self.BUTTON_ORDER
            if self.standard_buttons & standard
        ]

        button_width = min(
            145,
            (
                340 - 12 * (
                    len(visible_buttons) - 1
                )
            ) // max(1, len(visible_buttons))
        )

        # PROCESS BUTTONS
        for standard in visible_buttons:

            text = self.get_button_text(
                standard
            )

            # CREATE BUTTON
            button = QPushButton(text)

            button.setObjectName(
                "dialogSecondaryButton"
            )

            # CHECK USER CONFIRMATION
            if standard in (
                StandardButton.Ok,
                StandardButton.Yes,
                StandardButton.Save,
                StandardButton.Retry
            ):
                button.setObjectName(
                    "dialogPrimaryButton"
                )

            # CHECK USER CONFIRMATION
            if (
                standard == StandardButton.Yes
                and "delete" in self.title_text.lower()
            ):
                button.setObjectName(
                    "dialogDangerButton"
                )

            button.setFixedSize(
                button_width,
                40
            )

            button.setCursor(
                Qt.CursorShape.PointingHandCursor
            )

            button.setAutoDefault(False)

            # CONNECT BUTTON SIGNAL
            button.clicked.connect(
                lambda checked=False,
                value=standard:
                self.finish_with(value)
            )

            self.button_widgets[standard] = button

            button_layout.addWidget(
                button,
                alignment=center
            )

        self.body_layout.addLayout(
            button_layout
        )

        layout.addWidget(body)

    # ADJUST DIALOG HEIGHT
    def update_content_height(self):

        self.title_label.ensurePolished()
        self.message_label.ensurePolished()

        title_height = (
            self.title_label.heightForWidth(340)
        )

        message_height = (
            self.message_label.heightForWidth(340)
        )

        self.title_label.setMinimumHeight(
            max(30, title_height + 4)
        )

        self.message_label.setFixedHeight(
            max(44, message_height + 8)
        )

        self.body_layout.invalidate()
        self.body_layout.activate()

        self.layout().invalidate()
        self.layout().activate()

        self.adjustSize()

        required_height = max(
            self.sizeHint().height(),
            self.minimumSizeHint().height()
        )

        self.setMinimumHeight(
            required_height
        )

        self.resize(
            420,
            required_height
        )

    # SET DIALOG BUTTON LABELS
    def get_button_text(self, standard):

        title = self.title_text.lower()

        # CHECK USER CONFIRMATION
        if standard == StandardButton.Ok:

            if self.kind == "error":
                return "Try Again"

            if self.kind == "success":
                return "Done"

        # CHECK USER CONFIRMATION
        if standard == StandardButton.Yes:

            if "logout" in title:
                return "Logout"

            if "delete" in title:
                return "Delete"

            if "submit" in title:
                return "Submit"

            if "save" in title:
                return "Save"

            if "update" in title:
                return "Update"

            if "confirm" in title:
                return "Confirm"

        # CHECK USER CONFIRMATION
        if standard == StandardButton.No:

            if self.kind == "confirmation":
                return "Cancel"

        return self.BUTTON_LABELS.get(
            standard,
            "OK"
        )

    # SET DEFAULT BUTTON
    def configure_default_button(self):

        default = self.default_button

        if default not in self.button_widgets:

            for candidate in (
                StandardButton.Cancel,
                StandardButton.No,
                StandardButton.Ok,
                StandardButton.Close,
                StandardButton.Yes
            ):
                if candidate in self.button_widgets:
                    default = candidate
                    break

        button = self.button_widgets.get(default)

        if button is not None:
            button.setDefault(True)

            button.setFocus(
                Qt.FocusReason.OtherFocusReason
            )

    # RETURN SELECTED BUTTON
    def finish_with(self, standard):

        self.selected_button = standard

        self.done(int(standard.value))

    # HANDLE DIALOG CANCELLATION
    def reject(self):

        for standard in (
            StandardButton.Cancel,
            StandardButton.No,
            StandardButton.Close,
            StandardButton.Ok
        ):
            if standard in self.button_widgets:
                self.finish_with(standard)
                return

        self.finish_with(
            StandardButton.NoButton
        )

    # APPLY DIALOG THEME
    def apply_theme(self):

        dark = is_dark_mode()

        background = (
            "#20242C" if dark else "#FFFFFF"
        )

        text = (
            "#F1F3F6" if dark else "#191B20"
        )

        muted = (
            "#ADB8C8" if dark else "#676C76"
        )

        border = (
            "#414854" if dark else "#DADDE3"
        )

        hover = (
            "#343A44" if dark else "#F4F5F7"
        )

        # APPLY INTERFACE STYLING
        self.setStyleSheet(f"""

            QDialog#internTrackDialog {{
                background-color: {background};
                border: 1px solid {border};
            }}

            QWidget {{
                font-family: "Segoe UI";
                color: {text};
            }}

            QLabel {{
                background: transparent;
                border: none;
                padding: 0px;
                margin: 0px;
            }}

            QFrame#dialogAccent {{
                background-color: #F5C518;
                border: none;
            }}

            QFrame#dialogSeparator {{
                background-color: {border};
                border: none;
            }}

            QLabel#dialogBrand {{
                font-size: 20px;
                font-weight: 800;
            }}

            QLabel#dialogTitle {{
                font-size: 23px;
                font-weight: 700;
                color: {text};
            }}

            QLabel#dialogMessage {{
                font-size: 13px;
                font-weight: 400;
                color: {muted};
                background: transparent;
                border: none;
                padding: 0px;
            }}

            QPushButton#dialogCloseButton {{
                background: transparent;
                border: none;
                color: {muted};
                font-size: 23px;
                border-radius: 5px;
                padding: 0px;
            }}

            QPushButton#dialogCloseButton:hover {{
                background-color: #DC4149;
                color: #FFFFFF;
            }}

            QPushButton#dialogPrimaryButton {{
                background-color: #F5C518;
                color: #191B20;
                border: 1px solid #D8AD18;
                border-radius: 6px;
                padding: 0px;
                font-size: 13px;
                font-weight: 600;
            }}

            QPushButton#dialogPrimaryButton:hover {{
                background-color: #FFDA44;
            }}

            QPushButton#dialogPrimaryButton:pressed {{
                background-color: #D8AD18;
            }}

            QPushButton#dialogSecondaryButton {{
                background-color: {background};
                color: {text};
                border: 1px solid {border};
                border-radius: 6px;
                padding: 0px;
                font-size: 13px;
                font-weight: 600;
            }}

            QPushButton#dialogSecondaryButton:hover {{
                background-color: {hover};
                border-color: #D8AD18;
            }}

            QPushButton#dialogDangerButton {{
                background-color: #DC4149;
                color: #FFFFFF;
                border: 1px solid #DC4149;
                border-radius: 6px;
                padding: 0px;
                font-size: 13px;
                font-weight: 600;
            }}

            QPushButton#dialogDangerButton:hover {{
                background-color: #C7353D;
            }}

            QPushButton#dialogPrimaryButton:focus,
            QPushButton#dialogSecondaryButton:focus,
            QPushButton#dialogDangerButton:focus {{
                border: 2px solid #D8AD18;
            }}

        """)


# IDENTIFY DIALOG TYPE
def determine_kind(method, title):

    title = str(title).lower()

    if method == "question":
        return "confirmation"

    if method == "critical":
        return "error"

    if any(word in title for word in (
        "failed",
        "error",
        "failure"
    )):
        return "error"

    if method == "warning":
        return "warning"

    if any(word in title for word in (
        "success",
        "saved",
        "updated",
        "submitted",
        "complete"
    )):
        return "success"

    return "information"


# HANDLE CUSTOM MESSAGE BOXES
def create_handler(method):

    # HANDLER
    def handler(
        parent,
        title,
        text,
        buttons=None,
        defaultButton=StandardButton.NoButton
    ):

        if buttons is None:

            if method == "question":
                buttons = (
                    StandardButton.Yes
                    | StandardButton.No
                )

            else:
                buttons = StandardButton.Ok

        supported = StandardButton.NoButton

        for button in InternTrackDialog.BUTTON_ORDER:
            supported |= button

        button_count = sum(
            bool(buttons & button)
            for button in InternTrackDialog.BUTTON_ORDER
        )

        # CHECK USER CONFIRMATION
        if (
            buttons == StandardButton.NoButton
            or buttons.value & ~supported.value
            or button_count > 3
        ):
            return _original_methods[method](
                parent,
                title,
                text,
                buttons,
                defaultButton
            )

        dialog = InternTrackDialog(
            parent,
            title,
            text,
            determine_kind(method, title),
            buttons,
            defaultButton
        )

        # OPEN MODAL DIALOG
        dialog.exec()

        return dialog.selected_button

    return handler


# INITIALIZE CUSTOM DIALOGS
def install_dialog_theme():

    global _installed

    if _installed:
        return

    if QApplication.instance() is None:
        return

    QMessageBox.information = staticmethod(
        create_handler("information")
    )

    QMessageBox.warning = staticmethod(
        create_handler("warning")
    )

    QMessageBox.critical = staticmethod(
        create_handler("critical")
    )

    QMessageBox.question = staticmethod(
        create_handler("question")
    )

    _installed = True