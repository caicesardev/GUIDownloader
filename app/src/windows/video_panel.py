from collections.abc import Iterable
from pathlib import Path
from typing import Any

from PySide6.QtCore import QEvent, QSignalBlocker, QUrl, Signal
from PySide6.QtGui import QDesktopServices, QPixmap
from PySide6.QtWidgets import QComboBox, QFileDialog, QWidget

from src.models.download_progress import DownloadProgress, DownloadStage
from src.models.download_request import (
    AudioDownloadRequest,
    AudioOutput,
    DownloadRequest,
    VideoDownloadRequest,
)
from src.models.failure import Failure
from src.models.video_metadata import VideoMetadata
from src.services.thumbnail_loader import ThumbnailLoader
from src.settings.preferences import Preferences
from src.utils.pixmaps import cover_rounded
from ui.VideoPanel_ui import Ui_VideoPanel

THUMBNAIL_RADIUS = 7
POPUP_PADDING = 28
SUCCESS_PICTURE = ":/res/images/cats/done.svg"
FAILURE_PICTURE = ":/res/images/cats/failure.svg"

ComboOptions = Iterable[tuple[str, Any]]
DownloadOutcome = Path | Failure


class VideoPanel(QWidget, Ui_VideoPanel):
    download_requested = Signal(object)
    cancel_requested = Signal()
    settings_requested = Signal()
    outcome_changed = Signal()

    def __init__(self, preferences: Preferences, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setupUi(self)
        self._preferences = preferences
        self._metadata: VideoMetadata | None = None
        self._progress: DownloadProgress | None = None
        self._outcome: DownloadOutcome | None = None
        self._thumbnail_loader = ThumbnailLoader(self)
        self._connect_signals()
        self.show_destination()
        self._render_state()

    def _connect_signals(self) -> None:
        self.combo_video_quality.currentIndexChanged.connect(self._show_video_containers)
        for selector in (
            self.combo_video_quality,
            self.combo_video_format,
            self.combo_audio_quality,
            self.combo_audio_format,
        ):
            selector.currentIndexChanged.connect(self._render_download_button)
        self.tab_widget.currentChanged.connect(self._render_download_button)
        self.btn_change_destination.clicked.connect(self._choose_destination)
        self.btn_download.clicked.connect(self._toggle_download)
        self.btn_open_file.clicked.connect(self._open_file)
        self.btn_open_folder.clicked.connect(self._open_folder)
        self.btn_outcome_settings.clicked.connect(self.settings_requested)
        self._thumbnail_loader.loaded.connect(self._show_thumbnail)

    @property
    def has_finished_download(self) -> bool:
        return isinstance(self._outcome, Path)

    def show_metadata(self, metadata: VideoMetadata) -> None:
        self._metadata = metadata
        self._outcome = None
        self.lbl_title.setText(metadata.title)
        self.lbl_details.setText(metadata.details)
        self.lbl_thumbnail.clear()
        self._thumbnail_loader.load(metadata.thumbnail_url)
        self._show_formats(metadata)
        self.tab_widget.setCurrentWidget(self.video_tab if metadata.video_formats else self.audio_tab)
        self._render_state()

    def show_destination(self) -> None:
        self.destination_edit.setText(str(self._preferences.download_directory))

    def start_progress(self) -> None:
        self._outcome = None
        self.show_progress(DownloadProgress(DownloadStage.PREPARING))

    def show_progress(self, progress: DownloadProgress) -> None:
        if self._is_cancelling():
            return
        self._progress = progress
        self._render_state()

    def finish_progress(self, outcome: DownloadOutcome | None = None) -> None:
        self._progress = None
        self._outcome = outcome
        self._render_state()

    def show_failure(self, failure: Failure) -> None:
        self.finish_progress(failure)

    def set_cancellable(self, cancellable: bool) -> None:
        self.btn_download.setEnabled(cancellable and not self._is_cancelling())

    def _is_cancelling(self) -> bool:
        return self._progress is not None and self._progress.stage is DownloadStage.CANCELLING

    def _show_formats(self, metadata: VideoMetadata) -> None:
        self._fill_combo(self.combo_video_quality, ((video.label, video) for video in metadata.video_formats))
        self._fill_combo(self.combo_audio_quality, ((audio.label, audio) for audio in metadata.audio_formats))
        self._fill_combo(
            self.combo_audio_format,
            ((output.label, output) for output in AudioOutput if metadata.audio_formats),
        )

    def _show_video_containers(self) -> None:
        video_format = self.combo_video_quality.currentData()
        containers = video_format.compatible_containers if video_format else ()
        self._fill_combo(self.combo_video_format, ((container.upper(), container) for container in containers))

    @staticmethod
    def _fill_combo(combo: QComboBox, options: ComboOptions) -> None:
        with QSignalBlocker(combo):
            combo.clear()
            for label, value in options:
                combo.addItem(label, value)
            combo.setCurrentIndex(0 if combo.count() else -1)
        combo.view().setMinimumWidth(combo.view().sizeHintForColumn(0) + POPUP_PADDING)
        combo.setEnabled(combo.count() > 0)
        combo.currentIndexChanged.emit(combo.currentIndex())

    def _show_thumbnail(self, thumbnail: QPixmap) -> None:
        self.lbl_thumbnail.setPixmap(
            cover_rounded(thumbnail, self.lbl_thumbnail.contentsRect().size(), THUMBNAIL_RADIUS, self.devicePixelRatio())
        )

    def _choose_destination(self) -> None:
        directory = QFileDialog.getExistingDirectory(
            self, self.tr("Choose a folder"), str(self._preferences.download_directory)
        )
        if directory:
            self._preferences.download_directory = Path(directory)
            self.show_destination()

    def _toggle_download(self) -> None:
        if self._progress is not None:
            self.cancel_requested.emit()
            self.show_progress(DownloadProgress(DownloadStage.CANCELLING))
            return
        request = self._selected_request()
        if request is not None:
            self.download_requested.emit(request)

    def _selected_request(self) -> DownloadRequest | None:
        if self._metadata is None:
            return None
        if self.tab_widget.currentWidget() is self.audio_tab:
            return self._selected_audio_request(self._metadata)
        return self._selected_video_request(self._metadata)

    def _selected_video_request(self, metadata: VideoMetadata) -> VideoDownloadRequest | None:
        video_format = self.combo_video_quality.currentData()
        container = self.combo_video_format.currentData()
        if video_format is None or container is None:
            return None
        return VideoDownloadRequest(metadata.url, self._preferences.download_directory, video_format, container)

    def _selected_audio_request(self, metadata: VideoMetadata) -> AudioDownloadRequest | None:
        audio_format = self.combo_audio_quality.currentData()
        output = self.combo_audio_format.currentData()
        if audio_format is None or output is None:
            return None
        return AudioDownloadRequest(metadata.url, self._preferences.download_directory, audio_format, output)

    def _open_file(self) -> None:
        if isinstance(self._outcome, Path):
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self._outcome)))

    def _open_folder(self) -> None:
        if isinstance(self._outcome, Path):
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self._outcome.parent)))

    def _render_state(self) -> None:
        self.options_panel.setVisible(self._progress is None)
        self._render_progress()
        self._render_outcome()
        self._render_download_button()

    def _render_progress(self) -> None:
        progress = self._progress
        self.progress_panel.setVisible(progress is not None)
        if progress is None:
            return
        self.lbl_progress.setText(progress.description)
        self.progress_bar.setMaximum(0 if progress.percentage is None else 100)
        self.progress_bar.setValue(progress.percentage or 0)

    def _render_outcome(self) -> None:
        outcome = self._outcome
        self.outcome_frame.setVisible(outcome is not None)
        self.outcome_changed.emit()
        if outcome is None:
            return
        is_success = self.has_finished_download
        self.picture_outcome.source = SUCCESS_PICTURE if is_success else FAILURE_PICTURE
        self.lbl_outcome_title.setText(
            self.tr("Download complete") if is_success else self.tr("The download failed")
        )
        self.lbl_outcome_text.setText(outcome.name if is_success else outcome.message)
        self.btn_open_file.setVisible(is_success)
        self.btn_open_folder.setVisible(is_success)
        self.btn_outcome_settings.setVisible(not is_success and outcome.is_fixable_in_settings)
        self._set_style_property(self.outcome_frame, "outcome", "success" if is_success else "failure")

    @staticmethod
    def _set_style_property(widget: QWidget, name: str, value: str | bool) -> None:
        widget.setProperty(name, value)
        widget.style().unpolish(widget)
        widget.style().polish(widget)

    def _render_download_button(self) -> None:
        self._set_style_property(self.btn_download, "primary", self._progress is None)
        if self._progress is not None:
            self.btn_download.setText(self.tr("Cancel"))
            self.btn_download.setEnabled(not self._is_cancelling())
            return
        self.btn_download.setText(self.tr("Download"))
        self.btn_download.setEnabled(self._selected_request() is not None)

    def _retranslate_formats(self) -> None:
        for selector in (self.combo_video_quality, self.combo_audio_quality, self.combo_audio_format):
            for index in range(selector.count()):
                selector.setItemText(index, selector.itemData(index).label)

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.LanguageChange:
            self.retranslateUi(self)
            self._retranslate_formats()
            self._render_state()
        super().changeEvent(event)
