from PySide6.QtCore import QObject, QUrl, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest

TIMEOUT_MS = 10_000


class ThumbnailLoader(QObject):
    loaded = Signal(QPixmap)

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._network = QNetworkAccessManager(self)
        self._network.setTransferTimeout(TIMEOUT_MS)
        self._network.finished.connect(self._on_finished)
        self._current_reply: QNetworkReply | None = None

    def load(self, url: str) -> None:
        self._current_reply = self._network.get(QNetworkRequest(QUrl(url))) if url else None

    def _on_finished(self, reply: QNetworkReply) -> None:
        reply.deleteLater()
        if reply is not self._current_reply:
            return
        self._current_reply = None
        pixmap = QPixmap()
        if reply.error() == QNetworkReply.NetworkError.NoError and pixmap.loadFromData(reply.readAll()):
            self.loaded.emit(pixmap)
