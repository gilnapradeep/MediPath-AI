
import json
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

from backend.schemas.medical_report import MedicalReportExtraction
from backend.prompts.medical_prompts import MEDICAL_EXTRACTION_PROMPT


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY:
    raise ValueError("Gemini API key missing in .env")

client = genai.Client(api_key=API_KEY)


def extract_medical_data(
    report_text: str,
    max_retries: int = 3
) -> MedicalReportExtraction:

    if not report_text or not report_text.strip():
        raise ValueError("Report text cannot be empty.")

    prompt = MEDICAL_EXTRACTION_PROMPT.replace(
        "{report_text}",
        report_text
    )

    for attempt in range(max_retries):
        try:
            print(f"Calling Gemini (attempt {attempt + 1}/{max_retries})...")

            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config={
                    "response_mime_type": "application/json"
                }
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            extracted_json = json.loads(response.text)

            return MedicalReportExtraction.model_validate(
                extracted_json
            )

        except errors.ServerError as error:
            print(f"Gemini server unavailable: {error}")

            if attempt < max_retries - 1:
                wait_time = 3 * (attempt + 1)
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                raise RuntimeError(
                    "Gemini is temporarily unavailable. "
                    "Please try again later."
                ) from error

        except errors.APIError as error:
            raise RuntimeError(
                f"Gemini API request failed: {error}"
            ) from error

        except (json.JSONDecodeError, ValueError) as error:
            raise RuntimeError(
                f"Could not validate Gemini's extracted data: {error}"
            ) from error
