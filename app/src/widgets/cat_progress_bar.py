import math

from PySide6.QtCore import QElapsedTimer, QPointF, QRectF, QSize, Qt, QTimerEvent, QVariantAnimation
from PySide6.QtGui import (
    QColor,
    QGuiApplication,
    QHideEvent,
    QPainter,
    QPainterPath,
    QPainterPathStroker,
    QPaintEvent,
    QPalette,
    QPen,
    QShowEvent,
)
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QProgressBar, QWidget

import images_rc  # noqa: F401

HEAD_PICTURE = ":/res/images/cats/walker-head.svg"
INK = QColor("#14110f")
WHITE = QColor("#ffffff")
YARN_COLOR = QColor("#ff8a1f")

DRAWING_HEIGHT = 112
OUTLINE_WIDTH = 6
HALO_WIDTH = 14
TAIL_WIDTH = 13
HIPS = 76
SHOULDERS_MARGIN = 118
SHORTEST_BODY = 14
WALKING_BODY = 96
WALKER_WIDTH = 260
HEAD_SIZE = QSize(106, 95)
YARN_RADIUS = 21
PATCH_SPACING = 132

GROWTH_DURATION_MS = 350
FRAME_INTERVAL_MS = 33
WALKING_SPEED = 0.16
STEP_PERIOD_MS = 85


class CatProgressBar(QProgressBar):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._head = QSvgRenderer(HEAD_PICTURE, self)
        self._clock = QElapsedTimer()
        self._frame_timer = 0
        self._shown_value = 0.0
        self._growth = QVariantAnimation(self)
        self._growth.setDuration(GROWTH_DURATION_MS)
        self._growth.valueChanged.connect(self._show_value)
        self.valueChanged.connect(self._grow_to)

    def sizeHint(self) -> QSize:
        return QSize(480, 104)

    def minimumSizeHint(self) -> QSize:
        return QSize(240, 72)

    def showEvent(self, event: QShowEvent) -> None:
        self._clock.start()
        if not self._prefers_reduced_motion():
            self._frame_timer = self.startTimer(FRAME_INTERVAL_MS)
        super().showEvent(event)

    def hideEvent(self, event: QHideEvent) -> None:
        if self._frame_timer:
            self.killTimer(self._frame_timer)
            self._frame_timer = 0
        super().hideEvent(event)

    def timerEvent(self, event: QTimerEvent) -> None:
        if self._is_indeterminate():
            self.update()

    def _is_indeterminate(self) -> bool:
        return self.maximum() == self.minimum()

    @staticmethod
    def _prefers_reduced_motion() -> bool:
        hints = QGuiApplication.styleHints()
        accessibility = hints.accessibility()
        return accessibility.motionPreference() == Qt.MotionPreference.ReducedMotion

    def _grow_to(self, value: int) -> None:
        self._growth.stop()
        if value <= self._shown_value or self._prefers_reduced_motion():
            self._show_value(float(value))
            return
        self._growth.setStartValue(self._shown_value)
        self._growth.setEndValue(float(value))
        self._growth.start()

    def _show_value(self, value: float) -> None:
        self._shown_value = value
        self.update()

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        scale = self.height() / DRAWING_HEIGHT
        painter.scale(scale, scale)
        track_width = self.width() / scale
        if self._is_indeterminate():
            self._draw_walking_cat(painter, track_width)
        else:
            self._draw_growing_cat(painter, track_width)
        painter.end()

    def _draw_walking_cat(self, painter: QPainter, track_width: float) -> None:
        if self._prefers_reduced_motion():
            painter.translate((track_width - WALKER_WIDTH) / 2, 0)
            self._draw_cat(painter, WALKING_BODY)
            return
        elapsed = self._clock.elapsed()
        distance = elapsed * WALKING_SPEED % (track_width + WALKER_WIDTH)
        stretch = 12 * math.sin(elapsed / STEP_PERIOD_MS)
        painter.translate(distance - WALKER_WIDTH, 0)
        self._draw_cat(painter, WALKING_BODY + stretch)

    def _draw_growing_cat(self, painter: QPainter, track_width: float) -> None:
        longest_body = track_width - HIPS - SHOULDERS_MARGIN - YARN_RADIUS - HALO_WIDTH
        progress = self._shown_value / self.maximum()
        body_length = SHORTEST_BODY + (longest_body - SHORTEST_BODY) * progress
        self._draw_yarn(painter, HIPS + body_length + SHOULDERS_MARGIN, track_width)
        self._draw_cat(painter, body_length)

    def _draw_yarn(self, painter: QPainter, thread_start: float, track_width: float) -> None:
        center = QPointF(track_width - YARN_RADIUS - HALO_WIDTH / 2, 78)
        thread = QPen(self.palette().color(QPalette.ColorRole.WindowText), 4, Qt.PenStyle.DashLine)
        thread.setCapStyle(Qt.PenCapStyle.RoundCap)
        thread.setDashPattern([2, 3])
        if thread_start < center.x() - YARN_RADIUS:
            painter.setPen(thread)
            painter.drawLine(QPointF(thread_start, 97), QPointF(center.x() - YARN_RADIUS, 97))
        painter.setPen(QPen(WHITE, HALO_WIDTH))
        painter.setBrush(YARN_COLOR)
        painter.drawEllipse(center, YARN_RADIUS, YARN_RADIUS)
        painter.setPen(QPen(INK, OUTLINE_WIDTH))
        painter.drawEllipse(center, YARN_RADIUS, YARN_RADIUS)
        painter.setPen(QPen(INK, 4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        for offset in (-8, 2, 12):
            strand = QPainterPath(center + QPointF(offset - 10, 13 - abs(offset) / 3))
            strand.quadTo(center + QPointF(offset - 8, -8), center + QPointF(offset + 4, -14 + abs(offset) / 3))
            painter.drawPath(strand)

    def _draw_cat(self, painter: QPainter, body_length: float) -> None:
        body = self._body_path(body_length)
        tail = self._tail_path()
        silhouette = body.united(tail)
        painter.strokePath(silhouette, QPen(WHITE, HALO_WIDTH, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.fillPath(tail, INK)
        painter.strokePath(tail, QPen(INK, OUTLINE_WIDTH))
        painter.fillPath(body, WHITE)
        painter.fillPath(self._patches_path(body_length).intersected(body), INK)
        painter.strokePath(body, QPen(INK, OUTLINE_WIDTH, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        self._head.render(painter, QRectF(QPointF(HIPS + body_length - 2, 2), HEAD_SIZE))

    @staticmethod
    def _body_path(body_length: float) -> QPainterPath:
        back, front, top, bottom, belly = HIPS - 32, HIPS + body_length + 32, 48, 99, 85
        body = QPainterPath(QPointF(back, bottom))
        body.lineTo(back, top + 22)
        body.quadTo(back, top, back + 28, top)
        body.lineTo(front - 24, top)
        body.quadTo(front, top, front, top + 22)
        body.lineTo(front, bottom)
        body.lineTo(front - 24, bottom)
        body.lineTo(front - 24, belly)
        body.lineTo(back + 24, belly)
        body.lineTo(back + 24, bottom)
        body.closeSubpath()
        return body

    @staticmethod
    def _tail_path() -> QPainterPath:
        spine = QPainterPath(QPointF(HIPS - 24, 66))
        spine.cubicTo(HIPS - 62, 64, HIPS - 66, 40, HIPS - 48, 18)
        stroker = QPainterPathStroker()
        stroker.setWidth(TAIL_WIDTH)
        stroker.setCapStyle(Qt.PenCapStyle.RoundCap)
        return stroker.createStroke(spine).simplified()

    @staticmethod
    def _patches_path(body_length: float) -> QPainterPath:
        patches = QPainterPath()
        patches.addEllipse(QPointF(HIPS - 6, 54), 52, 26)
        for index in range(1, int(body_length // PATCH_SPACING) + 2):
            center = QPointF(HIPS + 24 + index * PATCH_SPACING, 48 + index % 2 * 4)
            patches.addEllipse(center, 50 - index % 3 * 7, 24 - index % 2 * 3)
        return patches
