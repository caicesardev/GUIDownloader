from PySide6.QtCore import QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QPainter, QPainterPath, QPixmap


def cover_rounded(pixmap: QPixmap, size: QSize, radius: int, device_pixel_ratio: float) -> QPixmap:
    canvas = QPixmap(size * device_pixel_ratio)
    canvas.setDevicePixelRatio(device_pixel_ratio)
    canvas.fill(Qt.GlobalColor.transparent)
    scaled = pixmap.scaled(
        canvas.size(),
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation,
    )
    scaled.setDevicePixelRatio(device_pixel_ratio)
    area = QRectF(0, 0, size.width(), size.height())
    outline = QPainterPath()
    outline.addRoundedRect(area, radius, radius)
    offset = scaled.deviceIndependentSize()
    origin = QPointF((area.width() - offset.width()) / 2, (area.height() - offset.height()) / 2)
    painter = QPainter(canvas)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setClipPath(outline)
    painter.drawPixmap(origin, scaled)
    painter.end()
    return canvas
