import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()

_TRUE_VALUES = {"1", "true", "yes", "on"}
_FALSE_VALUES = {"0", "false", "no", "off"}


def _env_bool(name: str, default: str = "false") -> bool:
    value = os.getenv(name, default).strip().lower()
    if value in _TRUE_VALUES:
        return True
    if value in _FALSE_VALUES:
        return False
    raise ValueError(
        f"{name} must be one of {sorted(_TRUE_VALUES | _FALSE_VALUES)}, "
        f"got {value!r}"
    )


@dataclass(frozen=True)
class Config:
    base_url: str = os.getenv("BASE_URL", "https://5element.by").strip().rstrip("/")
    headless: bool = _env_bool("HEADLESS", "true")
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    timeout: int = int(os.getenv("TIMEOUT", "30000"))
    tracing: bool = _env_bool("TRACING", "true")
    block_trackers: bool = _env_bool("BLOCK_TRACKERS", "true")
    viewport_width: int = int(os.getenv("VIEWPORT_WIDTH", "1920"))
    viewport_height: int = int(os.getenv("VIEWPORT_HEIGHT", "1080"))
    locale: str = os.getenv("LOCALE", "ru-RU")
    timezone: str = os.getenv("TIMEZONE", "Europe/Moscow")


config = Config()
