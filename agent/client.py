
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")


def get_client():
    if not API_KEY:
        raise ValueError(
            "OPENROUTER_API_KEY is missing. Check your .env file."
        )

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=API_KEY,
    )
