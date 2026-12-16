from core.runtime_paths import get_app_root

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

BASE_DIR = get_app_root()

load_dotenv(BASE_DIR / ".env")

MODEL = "gemini-3.1-flash-lite"


def ask_cloud(question):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "Cloud AI Error: API key missing."

    try:

        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                timeout=30000
            )
        )

        response = client.models.generate_content(
            model=MODEL,
            contents=question,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "Your name is SHIVA AI. "
                    "You are a professional personal AI assistant. "
                    "Understand Hindi, English and Hinglish. "
                    "Reply naturally in the user's language. "
                    "For Hinglish use simple Roman Hindi. "
                    "Give accurate and concise answers. "
                    "Keep voice responses conversational. "
                    "Do not invent information. "
                    "Do not claim to perform computer actions."
                ),
                temperature=0.4,
                max_output_tokens=512
            )
        )

        return (
            response.text
            or "Cloud AI Error: Empty response."
        )

    except Exception as e:

        return (
            "Cloud AI Error: "
            + type(e).__name__
        )


if __name__ == "__main__":

    print("SHIVA AI Cloud Brain Ready")
    print("Model:", MODEL)

    while True:

        question = input("\nYou: ")

        if question.lower().strip() == "exit":
            break

        print("\nSHIVA AI:", ask_cloud(question))
