from PySide6.QtCore import Property, Qt
from PySide6.QtSvgWidgets import QSvgWidget
from PySide6.QtWidgets import QWidget


class SvgPicture(QSvgWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._source = ""

    def _get_source(self) -> str:
        return self._source

    def _set_source(self, source: str) -> None:
        self._source = source
        self.load(source)
        self.renderer().setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)

    source = Property(str, _get_source, _set_source)
