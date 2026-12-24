import re

YOUTUBE_URL_PATTERN = re.compile(
    r"^(https?://)?([\w-]+\.)?(youtube\.com|youtube-nocookie\.com|youtu\.be)/\S+$",
    re.IGNORECASE,
)
VIDEO_ID_PATTERN = re.compile(r"(youtu\.be/|[?&]v=|/(shorts|live|embed)/)[\w-]{11}(?![\w-])", re.IGNORECASE)


def is_youtube_url(url: str) -> bool:
    return YOUTUBE_URL_PATTERN.match(url) is not None


def is_complete_video_url(url: str) -> bool:
    return is_youtube_url(url) and VIDEO_ID_PATTERN.search(url) is not None
