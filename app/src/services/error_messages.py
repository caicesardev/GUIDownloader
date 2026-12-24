import re
from collections.abc import Iterator

from yt_dlp.cookies import CookieLoadError
from yt_dlp.utils import YoutubeDLError

ERROR_PREFIX = "ERROR: "
BOT_CHECK_PATTERN = re.compile(r"confirm you.re not a bot", re.IGNORECASE)
BOT_CHECK_MESSAGE = (
    "YouTube pide confirmar que no eres un bot y ha bloqueado la petición.\n\n"
    "Espera un rato y vuelve a intentarlo, o elige en Archivo > Configuración un navegador "
    "en el que tengas iniciada tu sesión de YouTube.\n\n"
    "Si ya lo has elegido, comprueba en ese navegador que la sesión sigue abierta."
)
COOKIES_ERROR_MESSAGE = (
    "No se ha podido leer la sesión de YouTube del navegador elegido.\n\n"
    "Comprueba que está instalado, ciérralo por completo y vuelve a intentarlo. "
    "Chrome, Edge y otros navegadores basados en Chromium suelen impedirlo en Windows: prueba con Firefox.\n\n"
    "También puedes desactivar esta opción en Archivo > Configuración."
)


def describe_error(error: YoutubeDLError) -> str:
    if _is_cookies_error(error):
        return COOKIES_ERROR_MESSAGE
    message = str(error).removeprefix(ERROR_PREFIX).strip()
    if BOT_CHECK_PATTERN.search(message):
        return BOT_CHECK_MESSAGE
    return message


def _is_cookies_error(error: BaseException) -> bool:
    return any(isinstance(cause, CookieLoadError) for cause in _exception_chain(error))


def _exception_chain(error: BaseException | None) -> Iterator[BaseException]:
    while error is not None:
        yield error
        error = error.__cause__ or error.__context__
