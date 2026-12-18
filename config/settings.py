import os
from dotenv import load_dotenv

# Reads key=value pairs from your local .env file into os.environ
load_dotenv()


class Settings:
    BASE_URL = os.getenv("MUMZWORLD_BASE_URL", "https://www.mumzworld.com/en")
    EMAIL = os.getenv("MUMZWORLD_EMAIL")
    PASSWORD = os.getenv("MUMZWORLD_PASSWORD")
    SEARCH_TERM = os.getenv("MUMZWORLD_SEARCH_TERM", "diaper")

    APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
    ANDROID_UDID = os.getenv("ANDROID_UDID", "db46972d")
    APP_PACKAGE = os.getenv("APP_PACKAGE", "com.mumzworld.android")
    APP_ACTIVITY = os.getenv("APP_ACTIVITY", "com.mumzworld.android.MainActivity")

    @classmethod
    def validate_credentials(cls):
        if not cls.EMAIL or not cls.PASSWORD:
            raise ValueError(
                "Missing credentials: Set MUMZWORLD_EMAIL and MUMZWORLD_PASSWORD in your .env file."
            )