from typing import Any

from src.models.session_browser import SessionBrowser

SUPPORTED_JS_RUNTIMES = ("deno", "node", "bun")


def base_options(ffmpeg_location: str | None, session_browser: SessionBrowser) -> dict[str, Any]:
    options: dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
        "noplaylist": True,
        "color": "no_color",
        "js_runtimes": {runtime: {} for runtime in SUPPORTED_JS_RUNTIMES},
    }
    if ffmpeg_location:
        options["ffmpeg_location"] = ffmpeg_location
    if session_browser is not SessionBrowser.NONE:
        options["cookiesfrombrowser"] = (session_browser.identifier,)
    return options
