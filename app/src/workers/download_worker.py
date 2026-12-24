from pathlib import Path
from typing import Any

import yt_dlp
from PySide6.QtCore import QThread, Signal
from yt_dlp.utils import DownloadCancelled, YoutubeDLError

from src.models.download_progress import DownloadProgress, DownloadStage
from src.models.download_request import DownloadRequest
from src.services.failure_parser import parse_failure

OUTPUT_TEMPLATE = "%(title)s.%(ext)s"
NO_CODEC = "none"
STAGE_BY_POSTPROCESSOR = {
    "Merger": DownloadStage.MERGING,
    "ExtractAudio": DownloadStage.CONVERTING,
}


class DownloadWorker(QThread):
    progress_changed = Signal(object)
    completed = Signal(str)
    failed = Signal(object)
    cancelled = Signal()
    cancellable_changed = Signal(bool)

    def __init__(self, request: DownloadRequest, ydl_options: dict[str, Any]) -> None:
        super().__init__()
        self._request = request
        self._ydl_options = ydl_options
        self._cancel_requested = False
        self._partial_files: set[Path] = set()

    def request_cancel(self) -> None:
        self._cancel_requested = True

    def run(self) -> None:
        try:
            with yt_dlp.YoutubeDL(self._download_options()) as ydl:
                info = ydl.extract_info(self._request.url, download=True)
        except DownloadCancelled:
            self._remove_partial_files()
            self.cancelled.emit()
            return
        except YoutubeDLError as error:
            self.failed.emit(parse_failure(error))
            return
        self.completed.emit(self._final_filepath(info))

    def _download_options(self) -> dict[str, Any]:
        return {
            **self._ydl_options,
            **self._request.ydl_options(),
            "paths": {"home": str(self._request.destination)},
            "outtmpl": OUTPUT_TEMPLATE,
            "progress_hooks": [self._on_progress],
            "postprocessor_hooks": [self._on_postprocessing],
        }

    def _on_progress(self, progress: dict[str, Any]) -> None:
        if self._cancel_requested:
            raise DownloadCancelled()
        if progress["status"] != "downloading":
            return
        self._partial_files.add(Path(progress["tmpfilename"]))
        self.cancellable_changed.emit(True)
        self.progress_changed.emit(self._to_download_progress(progress))

    def _on_postprocessing(self, progress: dict[str, Any]) -> None:
        if progress["status"] == "started":
            self.cancellable_changed.emit(False)
            stage = STAGE_BY_POSTPROCESSOR.get(progress["postprocessor"], DownloadStage.PROCESSING)
            self.progress_changed.emit(DownloadProgress(stage))

    @staticmethod
    def _to_download_progress(progress: dict[str, Any]) -> DownloadProgress:
        has_video = progress.get("info_dict", {}).get("vcodec", NO_CODEC) != NO_CODEC
        total_bytes = progress.get("total_bytes") or progress.get("total_bytes_estimate")
        return DownloadProgress(
            stage=DownloadStage.VIDEO if has_video else DownloadStage.AUDIO,
            percentage=int(progress["downloaded_bytes"] * 100 / total_bytes) if total_bytes else None,
            bytes_per_second=progress.get("speed"),
            remaining_seconds=progress.get("eta"),
        )

    def _remove_partial_files(self) -> None:
        for partial_file in self._partial_files:
            partial_file.unlink(missing_ok=True)

    @staticmethod
    def _final_filepath(info: dict[str, Any]) -> str:
        downloads = info.get("requested_downloads") or [{}]
        return downloads[-1].get("filepath", "")
