
import json
import os

from dotenv import load_dotenv
from google import genai

from backend.schemas.explanation import MedicalReportExplanation
from backend.prompts.explanation_prompts import (
    MEDICAL_EXPLANATION_PROMPT
)


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY:
    raise ValueError("Gemini API key missing in .env")

client = genai.Client(api_key=API_KEY)


def explain_medical_report(report_data: dict) -> MedicalReportExplanation:
    if not report_data:
        raise ValueError("Report data cannot be empty.")

    report_json = json.dumps(report_data, ensure_ascii=False)

    prompt = MEDICAL_EXPLANATION_PROMPT.replace(
        "{report_data}",
        report_json
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    if not response.text:
        raise ValueError("Gemini returned an empty explanation.")

    result = json.loads(response.text)

    return MedicalReportExplanation.model_validate(result)
