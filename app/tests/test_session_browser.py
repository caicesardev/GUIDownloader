import unittest
from unittest.mock import patch

from yt_dlp.cookies import SUPPORTED_BROWSERS

from src.models.session_browser import SessionBrowser
from src.services.ydl_options import base_options


class SessionBrowserOptionsTest(unittest.TestCase):
    def test_does_not_read_cookies_by_default(self) -> None:
        self.assertNotIn("cookiesfrombrowser", base_options(None, SessionBrowser.NONE))

    def test_uses_cookies_of_the_selected_browser(self) -> None:
        self.assertEqual(base_options(None, SessionBrowser.FIREFOX)["cookiesfrombrowser"], ("firefox",))

    def test_offers_only_browsers_supported_by_yt_dlp(self) -> None:
        identifiers = {browser.identifier for browser in SessionBrowser if browser is not SessionBrowser.NONE}
        self.assertLessEqual(identifiers, SUPPORTED_BROWSERS)

    def test_hides_browsers_that_windows_cannot_read(self) -> None:
        with patch("sys.platform", "win32"):
            self.assertNotIn(SessionBrowser.CHROME, SessionBrowser.available())
            self.assertIn(SessionBrowser.FIREFOX, SessionBrowser.available())
            self.assertIs(SessionBrowser.from_identifier("chrome"), SessionBrowser.NONE)
        with patch("sys.platform", "linux"):
            self.assertIs(SessionBrowser.from_identifier("chrome"), SessionBrowser.CHROME)


if __name__ == "__main__":
    unittest.main()
