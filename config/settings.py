import os
from dotenv import load_dotenv

# Reads key=value pairs from your local .env file into os.environ
load_dotenv()


class Settings:
    BASE_URL = os.getenv("MUMZWORLD_BASE_URL", "https://www.mumzworld.com/en")
    EMAIL = os.getenv("MUMZWORLD_EMAIL")
    PASSWORD = os.getenv("MUMZWORLD_PASSWORD")
    SEARCH_TERM = os.getenv("MUMZWORLD_SEARCH_TERM", "diaper")

    @classmethod
    def validate_credentials(cls):
        if not cls.EMAIL or not cls.PASSWORD:
            raise ValueError(
                "Missing credentials: Set MUMZWORLD_EMAIL and MUMZWORLD_PASSWORD in your .env file."
            )