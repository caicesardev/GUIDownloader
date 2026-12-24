import math

from PySide6.QtCore import QPointF, QRectF, QSize, Qt, QTimerEvent
from PySide6.QtGui import QColor, QCursor, QHideEvent, QPainter, QPaintEvent, QShowEvent
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QWidget

import images_rc  # noqa: F401

ALERT_PICTURE = ":/res/images/cats/peek.svg"
HAPPY_PICTURE = ":/res/images/cats/peek-joy.svg"
WIDTH = 120
EDGE_HEIGHT_RATIO = 0.79
PUPIL_COLOR = QColor("#14110f")
PUPIL_CENTERS = (QPointF(66, 114), QPointF(136, 113))
PUPIL_RADII = QPointF(7, 10)
PUPIL_REACH = QPointF(7, 6)
FULL_REACH_DISTANCE = 160
LOOK_INTERVAL_MS = 60


class PeekingCat(QWidget):
    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self._alert = QSvgRenderer(ALERT_PICTURE, self)
        self._happy = QSvgRenderer(HAPPY_PICTURE, self)
        self._is_happy = False
        self._gaze = QPointF()
        self._look_timer = 0
        self.setFixedSize(self.sizeHint())

    def sizeHint(self) -> QSize:
        view = self._alert.viewBoxF()
        return QSize(WIDTH, round(WIDTH * view.height() / view.width()))

    def set_happy(self, is_happy: bool) -> None:
        self._is_happy = is_happy
        self.update()

    def peek_over(self, center_x: int, edge_y: int) -> None:
        self.move(center_x - self.width() // 2, edge_y - round(self.height() * EDGE_HEIGHT_RATIO))

    def showEvent(self, event: QShowEvent) -> None:
        self._look_timer = self.startTimer(LOOK_INTERVAL_MS)
        super().showEvent(event)

    def hideEvent(self, event: QHideEvent) -> None:
        self.killTimer(self._look_timer)
        super().hideEvent(event)

    def timerEvent(self, event: QTimerEvent) -> None:
        gaze = self._gaze_towards(QCursor.pos())
        if not self._is_happy and gaze != self._gaze:
            self._gaze = gaze
            self.update()

    def _gaze_towards(self, target: QPointF) -> QPointF:
        offset = target - self.mapToGlobal(self.rect().center())
        distance = math.hypot(offset.x(), offset.y())
        if not distance:
            return QPointF()
        strength = min(1, distance / FULL_REACH_DISTANCE) / distance
        return QPointF(round(offset.x() * strength, 2), round(offset.y() * strength, 2))

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        picture = self._happy if self._is_happy else self._alert
        picture.render(painter, QRectF(self.rect()))
        if not self._is_happy:
            self._draw_pupils(painter)
        painter.end()

    def _draw_pupils(self, painter: QPainter) -> None:
        view = self._alert.viewBoxF()
        painter.scale(self.width() / view.width(), self.height() / view.height())
        painter.translate(-view.topLeft())
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(PUPIL_COLOR)
        reach = QPointF(self._gaze.x() * PUPIL_REACH.x(), self._gaze.y() * PUPIL_REACH.y())
        for center in PUPIL_CENTERS:
            painter.drawEllipse(center + reach, PUPIL_RADII.x(), PUPIL_RADII.y())
