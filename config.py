import os

BASE_URL = "https://5element.by"

HEADLESS = os.getenv("HEADLESS", "0") == "1"
SLOW_MO = int(os.getenv("SLOW_MO", "500"))
