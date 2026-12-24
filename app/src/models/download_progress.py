from dataclasses import dataclass
from enum import Enum

from PySide6.QtCore import QT_TRANSLATE_NOOP, QCoreApplication

from src.utils.formatting import format_bytes, format_duration

SEPARATOR = " · "


class DownloadStage(Enum):
    PREPARING = QT_TRANSLATE_NOOP("DownloadStage", "Preparing the download…")
    VIDEO = QT_TRANSLATE_NOOP("DownloadStage", "Downloading video")
    AUDIO = QT_TRANSLATE_NOOP("DownloadStage", "Downloading audio")
    MERGING = QT_TRANSLATE_NOOP("DownloadStage", "Merging video and audio…")
    CONVERTING = QT_TRANSLATE_NOOP("DownloadStage", "Converting audio…")
    PROCESSING = QT_TRANSLATE_NOOP("DownloadStage", "Processing…")
    CANCELLING = QT_TRANSLATE_NOOP("DownloadStage", "Cancelling the download…")

    @property
    def label(self) -> str:
        return QCoreApplication.translate("DownloadStage", self.value)


@dataclass(frozen=True)
class DownloadProgress:
    stage: DownloadStage
    percentage: int | None = None
    bytes_per_second: float | None = None
    remaining_seconds: int | None = None

    @property
    def description(self) -> str:
        details = [self.stage.label]
        if self.percentage is not None:
            details.append(f"{self.percentage} %")
        if self.bytes_per_second:
            details.append(f"{format_bytes(self.bytes_per_second)}/s")
        if self.remaining_seconds:
            remaining = QCoreApplication.translate("DownloadProgress", "{time} left")
            details.append(remaining.format(time=format_duration(self.remaining_seconds)))
        return SEPARATOR.join(details)
