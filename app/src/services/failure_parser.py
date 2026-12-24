import re
from collections.abc import Iterator

from yt_dlp.cookies import CookieLoadError
from yt_dlp.networking.exceptions import TransportError
from yt_dlp.utils import YoutubeDLError

from src.models.failure import Failure, FailureKind

ERROR_PREFIX = "ERROR: "
KIND_BY_CAUSE = {
    CookieLoadError: FailureKind.BROWSER_SESSION,
    TransportError: FailureKind.NETWORK,
}
KIND_BY_MESSAGE = {
    re.compile(r"confirm you.re not a bot", re.IGNORECASE): FailureKind.BOT_CHECK,
    re.compile(
        r"video (is )?(unavailable|not available|private)|private video|video has been removed",
        re.IGNORECASE,
    ): FailureKind.UNAVAILABLE,
}


def parse_failure(error: YoutubeDLError) -> Failure:
    message = str(error).removeprefix(ERROR_PREFIX).strip()
    kind = _kind_from_causes(error) or _kind_from_message(message) or FailureKind.UNKNOWN
    return Failure(kind, message)


def _kind_from_causes(error: BaseException) -> FailureKind | None:
    for cause in _exception_chain(error):
        for exception_type, kind in KIND_BY_CAUSE.items():
            if isinstance(cause, exception_type):
                return kind
    return None


def _kind_from_message(message: str) -> FailureKind | None:
    return next((kind for pattern, kind in KIND_BY_MESSAGE.items() if pattern.search(message)), None)


def _exception_chain(error: BaseException | None) -> Iterator[BaseException]:
    while error is not None:
        yield error
        error = error.__cause__ or error.__context__
