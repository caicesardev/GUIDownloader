from enum import Enum

from PySide6.QtCore import QT_TRANSLATE_NOOP, QCoreApplication, Qt


class Theme(Enum):
    SYSTEM = ("", Qt.ColorScheme.Unknown, QT_TRANSLATE_NOOP("Theme", "Same as the system"))
    LIGHT = ("light", Qt.ColorScheme.Light, QT_TRANSLATE_NOOP("Theme", "Light"))
    DARK = ("dark", Qt.ColorScheme.Dark, QT_TRANSLATE_NOOP("Theme", "Dark"))

    def __init__(self, identifier: str, color_scheme: Qt.ColorScheme, source_label: str) -> None:
        self.identifier = identifier
        self.color_scheme = color_scheme
        self._source_label = source_label

    @property
    def label(self) -> str:
        return QCoreApplication.translate("Theme", self._source_label)

    @classmethod
    def from_identifier(cls, identifier: str) -> "Theme":
        return next((theme for theme in cls if theme.identifier == identifier), cls.SYSTEM)
