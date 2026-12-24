from PySide6.QtCore import Property, QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPaintEvent
from PySide6.QtWidgets import QFrame, QGroupBox, QPushButton, QStyle, QStyleOption

CARD_OFFSET = 6
CARD_RADIUS = 14
BUTTON_OFFSET = 4
BUTTON_RADIUS = 10
GROUP_TITLE_OVERLAP = 14


class HardShadow:
    shadow_offset = CARD_OFFSET
    shadow_radius = CARD_RADIUS
    shadow_top = 0
    _shadow_color = QColor()

    def paintEvent(self, event: QPaintEvent) -> None:
        if self.isEnabled():
            self._paint_shadow()
        super().paintEvent(event)

    def _paint_shadow(self) -> None:
        area = QRectF(self.rect()).adjusted(self.shadow_offset, self.shadow_top + self.shadow_offset, 0, 0)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._shadow_color)
        painter.drawRoundedRect(area, self.shadow_radius, self.shadow_radius)
        painter.end()

    def _get_shadow_color(self) -> QColor:
        return self._shadow_color

    def _set_shadow_color(self, color: QColor) -> None:
        self._shadow_color = color
        self.update()

    shadowColor = Property(QColor, _get_shadow_color, _set_shadow_color)


class HardShadowCard(HardShadow, QFrame):
    def paintEvent(self, event: QPaintEvent) -> None:
        super().paintEvent(event)
        option = QStyleOption()
        option.initFrom(self)
        painter = QPainter(self)
        self.style().drawPrimitive(QStyle.PrimitiveElement.PE_Widget, option, painter, self)
        painter.end()


class HardShadowGroupBox(HardShadow, QGroupBox):
    shadow_top = GROUP_TITLE_OVERLAP


class HardShadowButton(HardShadow, QPushButton):
    shadow_offset = BUTTON_OFFSET
    shadow_radius = BUTTON_RADIUS
