import unittest
from contextlib import redirect_stderr
from io import StringIO
from unittest.mock import patch

import yt_dlp
from yt_dlp.networking.exceptions import TransportError
from yt_dlp.utils import DownloadError

from src.models.failure import Failure, FailureKind
from src.models.session_browser import SessionBrowser
from src.services.failure_parser import parse_failure
from src.services.ydl_options import base_options
from src.workers.metadata_worker import MetadataWorker

URL = "https://www.youtube.com/watch?v=dP15zlyra3c"
BOT_CHECK_ERROR = (
    "ERROR: [youtube] dP15zlyra3c: Sign in to confirm you’re not a bot. "
    "Use --cookies-from-browser or --cookies for the authentication."
)


def reported_failure(browser: SessionBrowser = SessionBrowser.NONE) -> Failure:
    failures: list[Failure] = []
    worker = MetadataWorker(URL, base_options(None, browser))
    worker.failed.connect(failures.append)
    with redirect_stderr(StringIO()):
        worker.run()
    return failures[0]


class ParseFailureTest(unittest.TestCase):
    def test_recognizes_bot_check_with_any_apostrophe(self) -> None:
        for message in (BOT_CHECK_ERROR, BOT_CHECK_ERROR.replace("’", "'")):
            with self.subTest(message=message):
                self.assertIs(parse_failure(DownloadError(message)).kind, FailureKind.BOT_CHECK)

    def test_recognizes_unavailable_videos(self) -> None:
        for message in (
            "ERROR: [youtube] abc: Video unavailable",
            "ERROR: [youtube] abc: This video is not available",
            "ERROR: [youtube] abc: Private video. Sign in if you've been granted access to this video",
            "ERROR: [youtube] abc: This video has been removed by the uploader",
        ):
            with self.subTest(message=message):
                self.assertIs(parse_failure(DownloadError(message)).kind, FailureKind.UNAVAILABLE)

    def test_keeps_the_detail_of_other_errors(self) -> None:
        failure = parse_failure(DownloadError("ERROR: [youtube] abc: Unexpected answer"))
        self.assertIs(failure.kind, FailureKind.UNKNOWN)
        self.assertEqual(failure.message, "[youtube] abc: Unexpected answer")

    def test_offers_settings_only_when_they_can_fix_the_failure(self) -> None:
        self.assertTrue(Failure(FailureKind.BOT_CHECK).is_fixable_in_settings)
        self.assertFalse(Failure(FailureKind.NETWORK).is_fixable_in_settings)


class MetadataWorkerFailureTest(unittest.TestCase):
    def test_reports_bot_check(self) -> None:
        with patch.object(yt_dlp.YoutubeDL, "extract_info", side_effect=DownloadError(BOT_CHECK_ERROR)):
            self.assertIs(reported_failure().kind, FailureKind.BOT_CHECK)

    def test_reports_connection_problems(self) -> None:
        with patch.object(yt_dlp.YoutubeDL, "urlopen", side_effect=TransportError("getaddrinfo failed")):
            self.assertIs(reported_failure().kind, FailureKind.NETWORK)

    def test_reports_unreadable_browser_cookies(self) -> None:
        causes = (
            FileNotFoundError("could not find firefox cookies database"),
            PermissionError("database is locked"),
            DownloadError("Failed to decrypt with DPAPI"),
        )
        for cause in causes:
            with (
                self.subTest(cause=cause),
                patch("yt_dlp.cookies.extract_cookies_from_browser", side_effect=cause),
                patch.object(yt_dlp.YoutubeDL, "extract_info", lambda ydl, *_, **__: ydl.cookiejar),
            ):
                self.assertIs(reported_failure(SessionBrowser.FIREFOX).kind, FailureKind.BROWSER_SESSION)


if __name__ == "__main__":
    unittest.main()
