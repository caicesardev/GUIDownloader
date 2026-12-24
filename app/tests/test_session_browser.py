import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication
from yt_dlp.cookies import SUPPORTED_BROWSERS

from src.models.session_browser import SessionBrowser
from src.services.ydl_options import base_options
from src.settings.preferences import SESSION_BROWSER_KEY, Preferences
from src.windows.settings_window import SettingsWindow

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


class SessionBrowserOptionsTest(unittest.TestCase):
    def test_does_not_read_cookies_by_default(self) -> None:
        self.assertNotIn("cookiesfrombrowser", base_options(None, SessionBrowser.NONE))

    def test_uses_cookies_of_the_selected_browser(self) -> None:
        self.assertEqual(base_options(None, SessionBrowser.FIREFOX)["cookiesfrombrowser"], ("firefox",))

    def test_offers_only_browsers_supported_by_yt_dlp(self) -> None:
        identifiers = {browser.identifier for browser in SessionBrowser if browser is not SessionBrowser.NONE}
        self.assertLessEqual(identifiers, SUPPORTED_BROWSERS)


class SessionBrowserPreferenceTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.settings = QSettings(str(Path(directory.name) / "preferences.ini"), QSettings.Format.IniFormat)
        self.addCleanup(self.settings.sync)
        settings_patch = patch("src.settings.preferences.QSettings", return_value=self.settings)
        settings_patch.start()
        self.addCleanup(settings_patch.stop)
        self.preferences = Preferences()

    def test_is_disabled_by_default(self) -> None:
        self.assertIs(self.preferences.session_browser, SessionBrowser.NONE)

    def test_remembers_the_selected_browser(self) -> None:
        self.preferences.session_browser = SessionBrowser.EDGE
        self.assertIs(Preferences().session_browser, SessionBrowser.EDGE)

    def test_ignores_unknown_stored_browsers(self) -> None:
        self.settings.setValue(SESSION_BROWSER_KEY, "netscape")
        self.assertIs(self.preferences.session_browser, SessionBrowser.NONE)

    def test_settings_window_saves_the_selection(self) -> None:
        application = QApplication.instance() or QApplication([])
        window = SettingsWindow(self.preferences)
        self.assertIs(window.combo_session_browser.currentData(), SessionBrowser.NONE)
        window.combo_session_browser.setCurrentText(SessionBrowser.FIREFOX.label)
        self.assertIs(self.preferences.session_browser, SessionBrowser.FIREFOX)
        window.deleteLater()
        application.processEvents()


if __name__ == "__main__":
    unittest.main()
