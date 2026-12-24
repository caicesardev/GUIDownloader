from pathlib import Path
from typing import Any

from PySide6.QtCore import QEvent, QMimeData, QObject, QTimer
from PySide6.QtGui import QCloseEvent, QDragEnterEvent, QDropEvent
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox

from src.models.download_request import DownloadRequest
from src.models.failure import Failure, FailureKind
from src.models.video_metadata import VideoMetadata
from src.services.ffmpeg_locator import locate_ffmpeg
from src.services.ydl_options import base_options
from src.services.youtube_url import is_complete_video_url, is_youtube_url
from src.settings.preferences import Preferences
from src.widgets.peeking_cat import PeekingCat
from src.windows.about_window import AboutWindow
from src.windows.settings_window import SettingsWindow
from src.windows.video_panel import VideoPanel
from src.workers.download_worker import DownloadWorker
from src.workers.metadata_worker import MetadataWorker
from ui.MainWindow_ui import Ui_MainWindow

AUTOMATIC_LOOKUP_DELAY_MS = 400


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, preferences: Preferences) -> None:
        super().__init__()
        self.setupUi(self)
        self._preferences = preferences
        self._loaded_url = ""
        self._failure: Failure | None = None
        self._metadata_worker: MetadataWorker | None = None
        self._download_worker: DownloadWorker | None = None
        self._lookup_timer = QTimer(self)
        self._lookup_timer.setSingleShot(True)
        self._lookup_timer.setInterval(AUTOMATIC_LOOKUP_DELAY_MS)
        self.video_panel = VideoPanel(preferences, self)
        self.page_stack.addWidget(self.video_panel)
        self.peeking_cat = PeekingCat(self.central_widget)
        self.content_card.installEventFilter(self)
        self._restore_geometry()
        self._connect_signals()
        self.url_input.setFocus()

    def _restore_geometry(self) -> None:
        geometry = self._preferences.window_geometry
        if geometry is not None:
            self.restoreGeometry(geometry)

    def _connect_signals(self) -> None:
        self.url_input.textChanged.connect(self._on_url_changed)
        self.url_input.returnPressed.connect(self._look_up_video)
        self._lookup_timer.timeout.connect(self._look_up_video)
        self.btn_paste.clicked.connect(self._paste_url)
        self.btn_retry.clicked.connect(self._look_up_video)
        self.btn_failure_settings.clicked.connect(self._open_settings)
        self.btn_settings.clicked.connect(self._open_settings)
        self.btn_about.clicked.connect(self._open_about)
        self.video_panel.download_requested.connect(self._start_download)
        self.video_panel.cancel_requested.connect(self._cancel_download)
        self.video_panel.settings_requested.connect(self._open_settings)
        self.video_panel.outcome_changed.connect(self._show_mood)
        self.video_panel.outcome_changed.connect(lambda: QTimer.singleShot(0, self, self._grow_to_fit_content))
        self.page_stack.currentChanged.connect(self._show_mood)

    def _show_mood(self) -> None:
        is_showing_video = self.page_stack.currentWidget() is self.video_panel
        self.peeking_cat.set_happy(is_showing_video and self.video_panel.has_finished_download)

    def _grow_to_fit_content(self) -> None:
        needed_height = self.main_layout.totalHeightForWidth(self.width())
        if not self.isMaximized() and needed_height > self.height():
            self.resize(self.width(), needed_height)

    def _place_peeking_cat(self) -> None:
        free_space_center = (self.lbl_app_name.geometry().right() + self.btn_settings.geometry().left()) // 2
        self.peeking_cat.peek_over(free_space_center, self.content_card.geometry().top())

    def _on_url_changed(self, text: str) -> None:
        self.lbl_url_error.hide()
        self._lookup_timer.stop()
        if not text.strip():
            self._show_empty_page()
        elif is_complete_video_url(text.strip()):
            self._lookup_timer.start()

    def _show_empty_page(self) -> None:
        self._loaded_url = ""
        self.page_stack.setCurrentWidget(self.empty_card)

    def _paste_url(self) -> None:
        self._look_up_url(QApplication.clipboard().text())

    def _look_up_url(self, url: str) -> None:
        self.url_input.setText(url.strip())
        self._look_up_video()

    def _look_up_video(self) -> None:
        self._lookup_timer.stop()
        url = self.url_input.text().strip()
        if self._is_busy() or not url or url == self._loaded_url:
            return
        if not is_youtube_url(url):
            self.lbl_url_error.show()
            return
        worker = MetadataWorker(url, self._ydl_options())
        worker.metadata_ready.connect(self._show_metadata)
        worker.failed.connect(self._show_lookup_failure)
        worker.finished.connect(lambda: self._set_url_editable(True))
        self._metadata_worker = worker
        self._loaded_url = url
        self._set_url_editable(False)
        self.page_stack.setCurrentWidget(self.loading_card)
        worker.start()

    def _ydl_options(self) -> dict[str, Any]:
        return base_options(locate_ffmpeg(self._preferences.ffmpeg_location), self._preferences.session_browser)

    def _set_url_editable(self, editable: bool) -> None:
        self.url_input.setEnabled(editable)
        self.btn_paste.setEnabled(editable)

    def _show_metadata(self, metadata: VideoMetadata) -> None:
        if not metadata.has_formats:
            self._show_lookup_failure(Failure(FailureKind.NO_FORMATS))
            return
        self.video_panel.show_metadata(metadata)
        self.page_stack.setCurrentWidget(self.video_panel)

    def _show_lookup_failure(self, failure: Failure) -> None:
        self._loaded_url = ""
        self._failure = failure
        self._render_failure()
        self.page_stack.setCurrentWidget(self.failure_card)

    def _render_failure(self) -> None:
        if self._failure is not None:
            self.lbl_failure_text.setText(self._failure.message)
            self.btn_failure_settings.setVisible(self._failure.is_fixable_in_settings)

    def _start_download(self, request: DownloadRequest) -> None:
        if self._is_busy():
            return
        ffmpeg_location = locate_ffmpeg(self._preferences.ffmpeg_location)
        if request.requires_ffmpeg and ffmpeg_location is None:
            self.video_panel.show_failure(Failure(FailureKind.MISSING_FFMPEG))
            return
        worker = DownloadWorker(request, base_options(ffmpeg_location, self._preferences.session_browser))
        worker.progress_changed.connect(self.video_panel.show_progress)
        worker.cancellable_changed.connect(self.video_panel.set_cancellable)
        worker.completed.connect(self._show_download_completed)
        worker.failed.connect(self.video_panel.show_failure)
        worker.cancelled.connect(self.video_panel.finish_progress)
        worker.finished.connect(lambda: self._set_url_editable(True))
        self._download_worker = worker
        self._set_url_editable(False)
        self.video_panel.start_progress()
        worker.start()

    def _cancel_download(self) -> None:
        if self._download_worker is not None:
            self._download_worker.request_cancel()

    def _show_download_completed(self, filepath: str) -> None:
        self.video_panel.finish_progress(Path(filepath))
        QApplication.alert(self)

    def _is_busy(self) -> bool:
        is_looking_up = self._metadata_worker is not None and self._metadata_worker.isRunning()
        return is_looking_up or self._is_downloading()

    def _is_downloading(self) -> bool:
        return self._download_worker is not None and self._download_worker.isRunning()

    def _open_settings(self) -> None:
        SettingsWindow(self._preferences, self).exec()
        self.video_panel.show_destination()

    def _open_about(self) -> None:
        AboutWindow(self).exec()

    def _confirm_exit_during_download(self) -> bool:
        answer = QMessageBox.question(
            self,
            self.tr("Download in progress"),
            self.tr("There is a download in progress. Do you want to cancel it and exit?"),
        )
        return answer == QMessageBox.StandardButton.Yes

    def _stop_workers(self) -> None:
        self._cancel_download()
        for worker in (self._download_worker, self._metadata_worker):
            if worker is not None:
                worker.wait()

    @staticmethod
    def _dropped_url(mime_data: QMimeData) -> str:
        url = mime_data.urls()[0].toString() if mime_data.hasUrls() else mime_data.text().strip()
        return url if is_youtube_url(url) else ""

    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        if self._dropped_url(event.mimeData()) and not self._is_busy():
            event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent) -> None:
        self._look_up_url(self._dropped_url(event.mimeData()))
        event.acceptProposedAction()

    def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        if watched is self.content_card and event.type() in (QEvent.Type.Move, QEvent.Type.Resize):
            self._place_peeking_cat()
        return super().eventFilter(watched, event)

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.LanguageChange:
            self.retranslateUi(self)
            self._render_failure()
            QTimer.singleShot(0, self, self._place_peeking_cat)
        super().changeEvent(event)

    def closeEvent(self, event: QCloseEvent) -> None:
        if self._is_downloading() and not self._confirm_exit_during_download():
            event.ignore()
            return
        self._preferences.window_geometry = self.saveGeometry()
        self.hide()
        self._stop_workers()
        event.accept()
