from PyQt6.QtCore import (
    Qt,
    QObject,
    QEvent,
    QTimer,
    QRect,
    QSettings,
    QPropertyAnimation,
    QVariantAnimation,
    QEasingCurve
)

from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QMessageBox,
    QPushButton,
    QFrame
)


PAGE_DURATION = 0
AUTH_DURATION = 0
DIALOG_DURATION = 150
HOVER_DURATION = 0
PRESS_DURATION = 0
COUNTER_DURATION = 300
THEME_DURATION = 0
NAVIGATION_DURATION = 160

_controller = None


# ANIMATION SETTINGS
def animation_settings():
    return QSettings(
        "InternTrack",
        "InternTrack"
    )


# ANIMATIONS ENABLED
def animations_enabled():
    return True


# STOP EXISTING ANIMATION
def stop_animation(widget, name):
    animation = getattr(
        widget,
        name,
        None
    )

    if animation is not None:
        animation.stop()
        animation.deleteLater()

        setattr(widget, name, None)


# FADE IN
def fade_in(widget, duration=PAGE_DURATION):
    if widget is None:
        return

    if _controller is not None:
        _controller.schedule_navigation()


# ANIMATE APPLICATION COUNT
def animate_counter(
    label,
    target,
    duration=COUNTER_DURATION,
    digits=2
):
    stop_animation(
        label,
        "_counter_animation"
    )

    target = int(target)

    # DISPLAY
    def display(value):
        label.setText(
            f"{int(value):0{digits}d}"
            '<span style="color: #F5C518;">.</span>'
        )

    if not animations_enabled():
        display(target)
        return

    previous = getattr(
        label,
        "_counter_value",
        0
    )

    label._counter_value = target

    if previous == target:
        display(target)
        return

    # CREATE VALUE ANIMATION
    animation = QVariantAnimation(label)

    animation.setStartValue(previous)
    animation.setEndValue(target)

    # SET ANIMATION DURATION
    animation.setDuration(duration)

    # SET ANIMATION CURVE
    animation.setEasingCurve(
        QEasingCurve.Type.OutCubic
    )

    animation.valueChanged.connect(display)

    animation.finished.connect(
        lambda: display(target)
    )

    label._counter_animation = animation

    animation.start()


# ANIMATE DIALOG ENTRANCE
def animate_dialog(dialog):
    stop_animation(
        dialog,
        "_dialog_animation"
    )

    if not animations_enabled():
        # SET WINDOW OPACITY
        dialog.setWindowOpacity(1.0)
        return

    if not dialog.isWindow():
        return

    # SET WINDOW OPACITY
    dialog.setWindowOpacity(0.90)

    # CREATE PROPERTY ANIMATION
    animation = QPropertyAnimation(
        dialog,
        b"windowOpacity",
        dialog
    )

    animation.setStartValue(0.90)
    animation.setEndValue(1.0)

    # SET ANIMATION DURATION
    animation.setDuration(
        DIALOG_DURATION
    )

    # SET ANIMATION CURVE
    animation.setEasingCurve(
        QEasingCurve.Type.OutCubic
    )

    # SET WINDOW OPACITY
    animation.finished.connect(
        lambda: dialog.setWindowOpacity(1.0)
    )

    dialog._dialog_animation = animation

    animation.start()


# ANIMATE NAVIGATION INDICATOR
def update_navigation():
    app = QApplication.instance()

    if app is None:
        return

    # UPDATE INTERFACE COMPONENTS
    for button in app.allWidgets():
        if not isinstance(button, QPushButton):
            continue

        if button.objectName() != "activeNavigation":
            continue

        if not button.isVisible():
            continue

        parent = button.parentWidget()

        if parent is None:
            continue

        indicator = getattr(
            parent,
            "_navigation_indicator",
            None
        )

        target = QRect(
            button.x(),
            button.y() + button.height() - 3,
            button.width(),
            3
        )

        if indicator is None:
            indicator = QFrame(parent)

            indicator.setObjectName(
                "animatedNavigationIndicator"
            )

            indicator.setAttribute(
                Qt.WidgetAttribute.WA_TransparentForMouseEvents
            )

            # APPLY INTERFACE STYLING
            indicator.setStyleSheet(
                "QFrame {"
                "background-color: #F5C518;"
                "border: none;"
                "}"
            )

            indicator.setGeometry(target)

            parent._navigation_indicator = indicator

            indicator.show()
            indicator.raise_()

            continue

        indicator.show()
        indicator.raise_()

        if indicator.geometry() == target:
            continue

        stop_animation(
            indicator,
            "_nav_animation"
        )

        if not animations_enabled():
            indicator.setGeometry(target)
            continue

        # CREATE PROPERTY ANIMATION
        animation = QPropertyAnimation(
            indicator,
            b"geometry",
            indicator
        )

        animation.setStartValue(
            indicator.geometry()
        )

        animation.setEndValue(target)

        # SET ANIMATION DURATION
        animation.setDuration(
            NAVIGATION_DURATION
        )

        # SET ANIMATION CURVE
        animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        indicator._nav_animation = animation

        animation.start()


# ANIMATION CONTROLLER CLASS
class AnimationController(QObject):
    # INITIALIZE COMPONENT
    def __init__(self, parent=None):
        super().__init__(parent)

        # CREATE TIMER
        self.navigation_timer = QTimer(self)

        self.navigation_timer.setSingleShot(True)

        self.navigation_timer.timeout.connect(
            update_navigation
        )

    # SCHEDULE NAVIGATION
    def schedule_navigation(self):
        self.navigation_timer.start(0)

    # EVENT FILTER
    def eventFilter(self, widget, event):
        event_type = event.type()

        if isinstance(widget, QDialog):
            if not isinstance(widget, QMessageBox):
                if event_type == QEvent.Type.Show:
                    animate_dialog(widget)

                elif event_type == QEvent.Type.Hide:
                    stop_animation(
                        widget,
                        "_dialog_animation"
                    )

                    # SET WINDOW OPACITY
                    widget.setWindowOpacity(1.0)

        if isinstance(widget, QPushButton):
            if widget.objectName() in (
                "navigationButton",
                "activeNavigation"
            ):
                if event_type in (
                    QEvent.Type.Show,
                    QEvent.Type.Resize,
                    QEvent.Type.Move,
                    QEvent.Type.MouseButtonRelease
                ):
                    self.schedule_navigation()

        return False


# INITIALIZE UI ANIMATIONS
def install_animations():
    global _controller

    app = QApplication.instance()

    if app is None:
        return

    if _controller is not None:
        return

    _controller = AnimationController(app)

    app.installEventFilter(_controller)