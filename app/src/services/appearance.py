from PySide6.QtCore import QLibraryInfo, QLocale, Qt, QTranslator
from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtWidgets import QApplication

import fonts_rc  # noqa: F401
import translations_rc  # noqa: F401
from src.models.language import Language
from src.models.theme import Theme
from src.windows.stylesheet import TEXT_FONT, build_stylesheet

APP_TRANSLATIONS_PATH = ":/translations"
APP_STYLE = "Fusion"
FONT_FILES = (
    ":/res/fonts/AtkinsonHyperlegibleNext-Variable.ttf",
    ":/res/fonts/BagelFatOne-Regular.ttf",
)
TEXT_POINT_SIZE = 11


def initialize_appearance(app: QApplication, language: Language, theme: Theme) -> None:
    app.setStyle(APP_STYLE)
    for font_file in FONT_FILES:
        QFontDatabase.addApplicationFont(font_file)
    app.setFont(QFont(TEXT_FONT, TEXT_POINT_SIZE))
    app.styleHints().colorSchemeChanged.connect(lambda _: _refresh_stylesheet(app))
    apply_language(app, language)
    apply_theme(app, theme)


def apply_language(app: QApplication, language: Language) -> None:
    for translator in app.findChildren(QTranslator):
        app.removeTranslator(translator)
        translator.deleteLater()
    code = resolve_language(language).code
    _install_translator(app, f"qtbase_{code}", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
    _install_translator(app, f"app_{code}", APP_TRANSLATIONS_PATH)


def resolve_language(language: Language) -> Language:
    if language is Language.SYSTEM:
        return Language.best_match(QLocale.system().uiLanguages())
    return language


def apply_theme(app: QApplication, theme: Theme) -> None:
    app.styleHints().setColorScheme(theme.color_scheme)
    _refresh_stylesheet(app)


def _install_translator(app: QApplication, name: str, directory: str) -> None:
    translator = QTranslator(app)
    if translator.load(name, directory):
        app.installTranslator(translator)


def _refresh_stylesheet(app: QApplication) -> None:
    is_dark = app.styleHints().colorScheme() == Qt.ColorScheme.Dark
    app.setStyleSheet(build_stylesheet(is_dark))
