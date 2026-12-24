import unittest
from contextlib import redirect_stderr
from io import StringIO
from unittest.mock import patch

import yt_dlp
from yt_dlp.utils import DownloadError

from src.models.session_browser import SessionBrowser
from src.services.error_messages import BOT_CHECK_MESSAGE, COOKIES_ERROR_MESSAGE, describe_error
from src.services.ydl_options import base_options
from src.workers.metadata_worker import MetadataWorker

URL = "https://www.youtube.com/watch?v=dP15zlyra3c"
BOT_CHECK_ERROR = (
    "ERROR: [youtube] dP15zlyra3c: Sign in to confirm you’re not a bot. "
    "Use --cookies-from-browser or --cookies for the authentication."
)


def reported_failure(worker: MetadataWorker) -> str:
    messages: list[str] = []
    worker.failed.connect(messages.append)
    worker.run()
    return messages[0]


class DescribeErrorTest(unittest.TestCase):
    def test_explains_bot_check(self) -> None:
        self.assertEqual(describe_error(DownloadError(BOT_CHECK_ERROR)), BOT_CHECK_MESSAGE)

    def test_explains_bot_check_with_straight_apostrophe(self) -> None:
        self.assertEqual(describe_error(DownloadError(BOT_CHECK_ERROR.replace("’", "'"))), BOT_CHECK_MESSAGE)

    def test_keeps_other_errors_without_prefix(self) -> None:
        error = DownloadError("ERROR: [youtube] abc: This video is unavailable")
        self.assertEqual(describe_error(error), "[youtube] abc: This video is unavailable")


class MetadataWorkerFailureTest(unittest.TestCase):
    def test_reports_bot_check(self) -> None:
        worker = MetadataWorker(URL, base_options(None, SessionBrowser.NONE))
        with patch.object(yt_dlp.YoutubeDL, "extract_info", side_effect=DownloadError(BOT_CHECK_ERROR)):
            self.assertEqual(reported_failure(worker), BOT_CHECK_MESSAGE)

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
                redirect_stderr(StringIO()),
                patch.object(yt_dlp.YoutubeDL, "extract_info", lambda ydl, *_, **__: ydl.cookiejar),
            ):
                worker = MetadataWorker(URL, base_options(None, SessionBrowser.FIREFOX))
                self.assertEqual(reported_failure(worker), COOKIES_ERROR_MESSAGE)


if __name__ == "__main__":
    unittest.main()
