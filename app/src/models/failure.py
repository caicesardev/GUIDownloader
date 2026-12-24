from dataclasses import dataclass
from enum import Enum

from PySide6.QtCore import QT_TRANSLATE_NOOP, QCoreApplication


class FailureKind(Enum):
    BOT_CHECK = QT_TRANSLATE_NOOP(
        "Failure",
        "YouTube wants to confirm that you are not a bot and has blocked the request. "
        "If you use a VPN, turn it off and try again. Otherwise wait a while, or choose in Settings a browser where you are signed in to YouTube. "
        "If you have already chosen one, check that you are still signed in there.",
    )
    BROWSER_SESSION = QT_TRANSLATE_NOOP(
        "Failure",
        "The YouTube session of the chosen browser could not be read. "
        "Close that browser completely, also from the system tray, and try again. "
        "If it still fails, sign in to YouTube with Firefox and choose it in Settings: "
        "on Windows it is the most reliable option. "
        "If you do not need the session, choose “Do not use” there.",
    )
    NETWORK = QT_TRANSLATE_NOOP(
        "Failure",
        "Could not connect to YouTube. Check your internet connection and try again.",
    )
    UNAVAILABLE = QT_TRANSLATE_NOOP(
        "Failure",
        "This video is not available. It may be private, deleted or restricted in your country.",
    )
    NO_FORMATS = QT_TRANSLATE_NOOP("Failure", "This video has no formats that can be downloaded.")
    MISSING_FFMPEG = QT_TRANSLATE_NOOP(
        "Failure",
        "This format needs FFmpeg and it was not found. Choose its folder in Settings.",
    )
    UNKNOWN = QT_TRANSLATE_NOOP("Failure", "Something went wrong.")


FIXABLE_IN_SETTINGS = frozenset({
    FailureKind.BOT_CHECK,
    FailureKind.BROWSER_SESSION,
    FailureKind.MISSING_FFMPEG,
})


@dataclass(frozen=True)
class Failure:
    kind: FailureKind
    detail: str = ""

    @property
    def message(self) -> str:
        if self.kind is FailureKind.UNKNOWN and self.detail:
            return self.detail
        return QCoreApplication.translate("Failure", self.kind.value)

    @property
    def is_fixable_in_settings(self) -> bool:
        return self.kind in FIXABLE_IN_SETTINGS
