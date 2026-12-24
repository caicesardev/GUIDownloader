from enum import Enum


class SessionBrowser(Enum):
    NONE = ("", "No usar")
    FIREFOX = ("firefox", "Firefox")
    CHROME = ("chrome", "Chrome")
    EDGE = ("edge", "Edge")
    BRAVE = ("brave", "Brave")
    OPERA = ("opera", "Opera")
    VIVALDI = ("vivaldi", "Vivaldi")

    def __init__(self, identifier: str, label: str) -> None:
        self.identifier = identifier
        self.label = label

    @classmethod
    def from_identifier(cls, identifier: str) -> "SessionBrowser":
        return next((browser for browser in cls if browser.identifier == identifier), cls.NONE)
