from collections.abc import Iterable
from enum import Enum

from PySide6.QtCore import QCoreApplication


class Language(Enum):
    SYSTEM = ("", "")
    ENGLISH = ("en", "English")
    SPANISH = ("es", "Español")
    FRENCH = ("fr", "Français")
    GERMAN = ("de", "Deutsch")
    ITALIAN = ("it", "Italiano")
    PORTUGUESE = ("pt_BR", "Português (Brasil)")

    def __init__(self, code: str, native_name: str) -> None:
        self.code = code
        self.native_name = native_name

    @property
    def label(self) -> str:
        return self.native_name or QCoreApplication.translate("Language", "Same as the system")

    @classmethod
    def from_code(cls, code: str) -> "Language":
        return next((language for language in cls if language.code == code), cls.SYSTEM)

    @classmethod
    def best_match(cls, locale_names: Iterable[str]) -> "Language":
        languages = {_base_code(language.code): language for language in cls if language is not cls.SYSTEM}
        matches = (languages.get(_base_code(name)) for name in locale_names)
        return next((language for language in matches if language is not None), cls.ENGLISH)


def _base_code(locale_name: str) -> str:
    return locale_name.replace("-", "_").split("_")[0].lower()
