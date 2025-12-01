import os
from dotenv import load_dotenv
import openai

# Load variables from .env file (for local development)
load_dotenv()

# Read API key from environment
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY is not set. Please add it to your .env or environment variables.")

openai.api_key = api_key


def generate_insight(prompt: str) -> str:
    """
    Uses OpenAI's ChatCompletion API to generate an insight.
    """
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",  # you can change this to another available model
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=200,
    )

    return response["choices"][0]["message"]["content"].strip()
