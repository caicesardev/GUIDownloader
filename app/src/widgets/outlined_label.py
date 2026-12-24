from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QFontMetricsF, QPainter, QPainterPath, QPaintEvent, QPen
from PySide6.QtWidgets import QLabel

FILL_COLOR = QColor("#ffffff")
OUTLINE_COLOR = QColor("#14110f")
OUTLINE_WIDTH = 8


class OutlinedLabel(QLabel):
    def sizeHint(self) -> QSize:
        metrics = QFontMetricsF(self.font())
        return QSize(
            round(metrics.horizontalAdvance(self.text())) + OUTLINE_WIDTH,
            round(metrics.height()) + OUTLINE_WIDTH,
        )

    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    def paintEvent(self, event: QPaintEvent) -> None:
        metrics = QFontMetricsF(self.font())
        text_width = metrics.horizontalAdvance(self.text())
        is_centered = bool(self.alignment() & Qt.AlignmentFlag.AlignHCenter)
        left = (self.width() - text_width) / 2 if is_centered else OUTLINE_WIDTH / 2
        baseline = (self.height() + metrics.ascent() - metrics.descent()) / 2
        letters = QPainterPath()
        letters.addText(left, baseline, self.font(), self.text())
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        outline = QPen(OUTLINE_COLOR, OUTLINE_WIDTH)
        outline.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        painter.strokePath(letters, outline)
        painter.fillPath(letters, FILL_COLOR)
        painter.end()
