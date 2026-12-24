import unittest
from pathlib import Path
from unittest.mock import patch

from PySide6.QtCore import QMimeData, QObject, QUrl, Signal

from support import WindowTestCase

from src.models.download_progress import DownloadProgress, DownloadStage
from src.models.download_request import AudioDownloadRequest, AudioOutput, VideoDownloadRequest
from src.models.failure import Failure, FailureKind
from src.models.language import Language
from src.models.media_format import AudioFormat, VideoFormat
from src.models.video_metadata import VideoMetadata
from src.services.appearance import apply_language
from src.windows.main_window import MainWindow

URL = "https://www.youtube.com/watch?v=aqz-KE-bpKQ"
METADATA = VideoMetadata(
    url=URL,
    title="Big Buck Bunny",
    channel="Blender",
    duration=635,
    thumbnail_url="",
    video_formats=(
        VideoFormat("315", "webm", "vp9", 2160, 60, None, "SDR", False),
        VideoFormat("18", "mp4", "avc1", 360, 30, None, "SDR", True),
    ),
    audio_formats=(AudioFormat("140", "m4a", "mp4a", 129, None, None),),
)


class FakeWorker(QObject):
    metadata_ready = Signal(object)
    progress_changed = Signal(object)
    cancellable_changed = Signal(bool)
    completed = Signal(str)
    failed = Signal(object)
    cancelled = Signal()
    finished = Signal()

    def __init__(self, target: object, ydl_options: dict) -> None:
        super().__init__()
        self.target = target
        self.running = False
        self.cancel_requested = False

    def start(self) -> None:
        self.running = True

    def finish(self) -> None:
        self.running = False
        self.finished.emit()

    def isRunning(self) -> bool:
        return self.running

    def request_cancel(self) -> None:
        self.cancel_requested = True

    def wait(self) -> None:
        self.running = False


class MainWindowTest(WindowTestCase):
    def setUp(self) -> None:
        super().setUp()
        for worker in ("MetadataWorker", "DownloadWorker"):
            worker_patch = patch(f"src.windows.main_window.{worker}", FakeWorker)
            worker_patch.start()
            self.addCleanup(worker_patch.stop)
        self.window = MainWindow(self.preferences)
        self.window.show()
        self.panel = self.window.video_panel
        self.addCleanup(self.window.deleteLater)

    def look_up(self) -> FakeWorker:
        self.window._look_up_url(URL)
        return self.window._metadata_worker

    def load_video(self) -> None:
        worker = self.look_up()
        worker.metadata_ready.emit(METADATA)
        worker.finish()

    def start_download(self) -> FakeWorker:
        self.load_video()
        self.panel.btn_download.click()
        return self.window._download_worker

    def test_starts_with_instructions(self) -> None:
        self.assertIs(self.window.page_stack.currentWidget(), self.window.empty_card)

    def test_rejects_other_links_next_to_the_field(self) -> None:
        self.window._look_up_url("https://vimeo.com/123")
        self.assertTrue(self.window.lbl_url_error.isVisible())
        self.assertIsNone(self.window._metadata_worker)
        self.window.url_input.setText("https://")
        self.assertFalse(self.window.lbl_url_error.isVisible())

    def test_looks_up_complete_links_automatically(self) -> None:
        self.window.url_input.setText(URL[:-1])
        self.assertFalse(self.window._lookup_timer.isActive())
        self.window.url_input.setText(URL)
        self.assertTrue(self.window._lookup_timer.isActive())

    def test_shows_the_video_and_its_formats(self) -> None:
        self.load_video()
        self.assertIs(self.window.page_stack.currentWidget(), self.panel)
        self.assertEqual(self.panel.lbl_details.text(), "Blender · 10:35")
        self.assertEqual(self.panel.combo_video_quality.count(), 2)
        self.assertTrue(self.panel.btn_download.isEnabled())
        self.assertTrue(self.window.url_input.isEnabled())

    def test_failed_lookup_can_be_retried(self) -> None:
        worker = self.look_up()
        worker.failed.emit(Failure(FailureKind.NETWORK))
        worker.finish()
        self.assertIs(self.window.page_stack.currentWidget(), self.window.failure_card)
        self.assertFalse(self.window.btn_failure_settings.isVisible())
        self.window.btn_retry.click()
        self.assertIsNot(self.window._metadata_worker, worker)
        self.assertIs(self.window.page_stack.currentWidget(), self.window.loading_card)

    def test_bot_check_offers_settings(self) -> None:
        worker = self.look_up()
        worker.failed.emit(Failure(FailureKind.BOT_CHECK))
        worker.finish()
        self.assertTrue(self.window.btn_failure_settings.isVisible())

    def test_videos_without_formats_are_reported(self) -> None:
        worker = self.look_up()
        worker.metadata_ready.emit(VideoMetadata(URL, "Live", "", 0, "", (), ()))
        worker.finish()
        self.assertIs(self.window.page_stack.currentWidget(), self.window.failure_card)

    def test_requests_the_selected_video_or_audio(self) -> None:
        self.assertIsInstance(self.start_download().target, VideoDownloadRequest)
        self.window._download_worker.finish()
        self.panel.finish_progress()
        self.panel.tab_widget.setCurrentWidget(self.panel.audio_tab)
        self.panel.btn_download.click()
        request = self.window._download_worker.target
        self.assertIsInstance(request, AudioDownloadRequest)
        self.assertIs(request.output, AudioOutput.MP3)

    def test_completed_download_offers_to_open_it(self) -> None:
        worker = self.start_download()
        worker.progress_changed.emit(DownloadProgress(DownloadStage.VIDEO, 64))
        self.assertEqual(self.panel.progress_bar.value(), 64)
        self.assertFalse(self.panel.options_panel.isVisible())
        self.assertFalse(self.window.url_input.isEnabled())
        worker.completed.emit(str(Path("folder") / "video.mp4"))
        worker.finish()
        self.assertTrue(self.panel.btn_open_folder.isVisible())
        self.assertEqual(self.panel.lbl_outcome_text.text(), "video.mp4")
        self.assertFalse(self.panel.progress_bar.isVisible())
        self.assertTrue(self.panel.options_panel.isVisible())
        self.assertTrue(self.panel.has_finished_download)
        self.assertTrue(self.window.url_input.isEnabled())

    def test_cancelling_ignores_late_progress(self) -> None:
        worker = self.start_download()
        self.panel.btn_download.click()
        worker.progress_changed.emit(DownloadProgress(DownloadStage.VIDEO, 70))
        worker.cancellable_changed.emit(True)
        self.assertTrue(worker.cancel_requested)
        self.assertFalse(self.panel.btn_download.isEnabled())
        self.assertEqual(self.panel.lbl_progress.text(), "Cancelling the download…")
        worker.cancelled.emit()
        worker.finish()
        self.assertEqual(self.panel.btn_download.text(), "Download")
        self.assertTrue(self.panel.btn_download.isEnabled())

    def test_changing_language_keeps_the_selection(self) -> None:
        self.load_video()
        self.panel.combo_video_quality.setCurrentIndex(1)
        apply_language(self.app, Language.SPANISH)
        self.app.processEvents()
        self.assertEqual(self.panel.btn_download.text(), "Descargar")
        self.assertEqual(self.panel.combo_video_quality.currentIndex(), 1)
        self.assertIn("con audio", self.panel.combo_video_quality.currentText())
        self.assertEqual(self.panel.lbl_title.text(), "Big Buck Bunny")

    def test_accepts_only_dropped_youtube_links(self) -> None:
        link, other = QMimeData(), QMimeData()
        link.setUrls([QUrl(URL)])
        other.setText("hello")
        self.assertEqual(self.window._dropped_url(link), URL)
        self.assertEqual(self.window._dropped_url(other), "")


if __name__ == "__main__":
    unittest.main()
