import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:

    base_url: str = os.getenv("BASE_URL", "https://5element.by")
    headless: bool = os.getenv("HEADLESS", "true").lower() == "true"
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    timeout: int = int(os.getenv("TIMEOUT", "30000"))
    retries: int = int(os.getenv("RETRIES", "2"))
    workers: int = int(os.getenv("PYTEST_WORKERS", "4"))


config = Config()
