from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Protocol

from PySide6.QtCore import QT_TRANSLATE_NOOP, QCoreApplication

from src.models.media_format import AudioFormat, VideoFormat

PREFERRED_AUDIO_EXTENSION_BY_CONTAINER = {"mp4": "m4a", "webm": "webm"}
BEST_AUDIO_QUALITY = "0"


class AudioOutput(Enum):
    MP3 = ("mp3", "MP3")
    M4A = ("m4a", "M4A (AAC)")
    OPUS = ("opus", "Opus")
    FLAC = ("flac", QT_TRANSLATE_NOOP("AudioOutput", "FLAC (lossless)"))
    WAV = ("wav", QT_TRANSLATE_NOOP("AudioOutput", "WAV (lossless)"))
    ORIGINAL = (None, QT_TRANSLATE_NOOP("AudioOutput", "Original (no conversion)"))

    def __init__(self, codec: str | None, source_label: str) -> None:
        self.codec = codec
        self._source_label = source_label

    @property
    def label(self) -> str:
        return QCoreApplication.translate("AudioOutput", self._source_label)

    @property
    def requires_conversion(self) -> bool:
        return self.codec is not None


class DownloadRequest(Protocol):
    @property
    def url(self) -> str: ...

    @property
    def destination(self) -> Path: ...

    @property
    def requires_ffmpeg(self) -> bool: ...

    def ydl_options(self) -> dict[str, Any]: ...


@dataclass(frozen=True)
class VideoDownloadRequest:
    url: str
    destination: Path
    video_format: VideoFormat
    container: str

    @property
    def requires_ffmpeg(self) -> bool:
        return not self.video_format.has_audio

    def ydl_options(self) -> dict[str, Any]:
        return {
            "format": self._format_selector(),
            "merge_output_format": self.container,
        }

    def _format_selector(self) -> str:
        video_id = self.video_format.format_id
        if self.video_format.has_audio:
            return video_id
        any_audio = f"{video_id}+bestaudio"
        preferred_extension = PREFERRED_AUDIO_EXTENSION_BY_CONTAINER.get(self.container)
        if preferred_extension is None:
            return any_audio
        return f"{video_id}+bestaudio[ext={preferred_extension}]/{any_audio}"


@dataclass(frozen=True)
class AudioDownloadRequest:
    url: str
    destination: Path
    audio_format: AudioFormat
    output: AudioOutput

    @property
    def requires_ffmpeg(self) -> bool:
        return self.output.requires_conversion

    def ydl_options(self) -> dict[str, Any]:
        options: dict[str, Any] = {"format": self.audio_format.format_id}
        if self.output.requires_conversion:
            options["postprocessors"] = [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": self.output.codec,
                "preferredquality": BEST_AUDIO_QUALITY,
            }]
        return options
