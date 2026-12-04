
import re
from typing import Optional

from backend.schemas.medical_report import (
    MedicalReportExtraction,
)


def parse_reference_range(
    reference_range: Optional[str]
) -> Optional[tuple[float, float]]:
    """
    Extract numeric lower and upper bounds from a reference range.

    Supports examples:
    12-16
    12 - 16 g/dL
    4,000-11,000
    """

    if not reference_range:
        return None

    cleaned = reference_range.replace(",", "")

    match = re.search(
        r"(-?\d+(?:\.\d+)?)\s*[-–—]\s*(-?\d+(?:\.\d+)?)",
        cleaned
    )

    if not match:
        return None

    lower = float(match.group(1))
    upper = float(match.group(2))

    if lower > upper:
        return None

    return lower, upper


def parse_numeric_value(
    value: Optional[str]
) -> Optional[float]:
    """
    Convert a simple numeric result into a float.
    """

    if not value:
        return None

    cleaned = value.replace(",", "").strip()

    match = re.fullmatch(
        r"[+-]?\d+(?:\.\d+)?",
        cleaned
    )

    if not match:
        return None

    return float(cleaned)


def analyze_observation(observation):
    """
    Compare a reported value against its report-provided range.

    This is a numerical comparison, not a diagnosis.
    """

    if observation.needs_verification:
        return {
            "test_name": observation.test_name,
            "value": observation.value,
            "unit": observation.unit,
            "reference_range": observation.reference_range,
            "status": "Needs verification",
            "explanation": "The extracted information needs manual verification."
        }

    value = parse_numeric_value(observation.value)

    reference = parse_reference_range(
        observation.reference_range
    )

    if value is None:
        status = "Cannot assess"
        explanation = "The reported value is missing or is not a simple number."

    elif reference is None:
        status = "Cannot assess"
        explanation = "A readable numeric reference range was not available."

    else:
        lower, upper = reference

        if value < lower:
            status = "Below report range"
            explanation = "The value is below the reference range printed in the report."

        elif value > upper:
            status = "Above report range"
            explanation = "The value is above the reference range printed in the report."

        else:
            status = "Within report range"
            explanation = "The value falls within the reference range printed in the report."

    return {
        "test_name": observation.test_name,
        "value": observation.value,
        "unit": observation.unit,
        "reference_range": observation.reference_range,
        "status": status,
        "explanation": explanation
    }


def analyze_medical_report(
    report: MedicalReportExtraction
) -> list[dict]:
    """
    Analyze every extracted observation.
    """

    return [
        analyze_observation(observation)
        for observation in report.observations
    ]
