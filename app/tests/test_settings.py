import unittest

from PySide6.QtCore import Qt

from support import WindowTestCase

from src.models.language import Language
from src.models.session_browser import SessionBrowser
from src.models.theme import Theme
from src.settings.preferences import LANGUAGE_KEY, SESSION_BROWSER_KEY, THEME_KEY, Preferences
from src.windows.settings_window import SettingsWindow


class PreferencesTest(WindowTestCase):
    def test_defaults_follow_the_system_and_do_not_use_the_browser_session(self) -> None:
        self.assertIs(self.preferences.language, Language.SYSTEM)
        self.assertIs(self.preferences.theme, Theme.SYSTEM)
        self.assertIs(self.preferences.session_browser, SessionBrowser.NONE)

    def test_remembers_choices(self) -> None:
        self.preferences.language = Language.PORTUGUESE
        self.preferences.theme = Theme.DARK
        self.preferences.session_browser = SessionBrowser.FIREFOX
        stored = Preferences()
        self.assertIs(stored.language, Language.PORTUGUESE)
        self.assertIs(stored.theme, Theme.DARK)
        self.assertIs(stored.session_browser, SessionBrowser.FIREFOX)

    def test_ignores_unknown_stored_values(self) -> None:
        for key in (LANGUAGE_KEY, THEME_KEY, SESSION_BROWSER_KEY):
            self.settings.setValue(key, "unknown")
        self.assertIs(self.preferences.language, Language.SYSTEM)
        self.assertIs(self.preferences.theme, Theme.SYSTEM)
        self.assertIs(self.preferences.session_browser, SessionBrowser.NONE)


class SettingsWindowTest(WindowTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.window = SettingsWindow(self.preferences)
        self.addCleanup(self.window.deleteLater)

    def test_changes_language_without_restarting(self) -> None:
        self.window.combo_language.setCurrentText(Language.SPANISH.native_name)
        self.app.processEvents()
        self.assertIs(self.preferences.language, Language.SPANISH)
        self.assertEqual(self.window.windowTitle(), "Configuración")
        self.assertEqual(self.window.combo_session_browser.currentText(), "No usar")
        self.assertIs(self.window.combo_language.currentData(), Language.SPANISH)

    def test_applies_and_saves_the_theme(self) -> None:
        self.window.combo_theme.setCurrentIndex(self.window.combo_theme.findText("Dark"))
        self.assertIs(self.preferences.theme, Theme.DARK)
        self.assertIsNot(Theme.DARK.color_scheme, Qt.ColorScheme.Unknown)

    def test_saves_the_session_browser(self) -> None:
        self.window.combo_session_browser.setCurrentText(SessionBrowser.FIREFOX.label)
        self.assertIs(self.preferences.session_browser, SessionBrowser.FIREFOX)


if __name__ == "__main__":
    unittest.main()
