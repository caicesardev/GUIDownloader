import sys
from enum import Enum

from PySide6.QtCore import QCoreApplication


class SessionBrowser(Enum):
    NONE = ("", "")
    FIREFOX = ("firefox", "Firefox")
    CHROME = ("chrome", "Chrome")
    EDGE = ("edge", "Edge")
    BRAVE = ("brave", "Brave")
    OPERA = ("opera", "Opera")
    VIVALDI = ("vivaldi", "Vivaldi")

    def __init__(self, identifier: str, name: str) -> None:
        self.identifier = identifier
        self._browser_name = name

    @property
    def label(self) -> str:
        return self._browser_name or QCoreApplication.translate("SessionBrowser", "Do not use")

    @classmethod
    def available(cls) -> tuple["SessionBrowser", ...]:
        if sys.platform != "win32":
            return tuple(cls)
        return tuple(browser for browser in cls if browser not in UNREADABLE_ON_WINDOWS)

    @classmethod
    def from_identifier(cls, identifier: str) -> "SessionBrowser":
        return next((browser for browser in cls.available() if browser.identifier == identifier), cls.NONE)


UNREADABLE_ON_WINDOWS = frozenset({SessionBrowser.CHROME, SessionBrowser.EDGE})
