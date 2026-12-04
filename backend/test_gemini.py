
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY:
    raise ValueError("Gemini API key missing in .env")

client = genai.Client(api_key=API_KEY)

prompt = """
You are MediPath AI, a healthcare information assistant.

Explain what a Complete Blood Count (CBC) test is
in simple English.

Use simple language.
Do not diagnose any disease.
"""

print(f"Testing Gemini model: {MODEL}")

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        print("\n========== MEDIPATH AI ==========\n")
        print(response.text)
        print("\n========== TEST SUCCESS ==========")

        break

    except errors.ServerError as error:
        print(f"Server error on attempt {attempt + 1}: {error}")

        if attempt < 2:
            time.sleep(3 * (attempt + 1))
        else:
            print("Gemini is currently unavailable.")

    except errors.APIError as error:
        print(f"Gemini API error: {error}")
        break
