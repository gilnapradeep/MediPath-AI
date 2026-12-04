
from backend.services.document_extractor import extract_text_from_pdf
from backend.services.medical_parser import extract_medical_data
from backend.services.range_analyzer import analyze_medical_report
from backend.services.report_explainer import explain_medical_report


def process_medical_report(pdf_path: str) -> dict:

    print("\n[1/4] Extracting PDF text...")

    extracted_text = extract_text_from_pdf(pdf_path)

    if (
        not extracted_text.strip()
        or extracted_text.startswith("No readable text found")
    ):
        raise ValueError(
            "No readable text found. OCR is required."
        )

    print("[2/4] Extracting medical data...")

    medical_data = extract_medical_data(extracted_text)

    print("[3/4] Analyzing report reference ranges...")

    analysis = analyze_medical_report(medical_data)

    result = {
        "report_type": medical_data.report_type,
        "observations": [
            item.model_dump()
            for item in medical_data.observations
        ],
        "analysis": analysis,
        "extraction_warnings": medical_data.extraction_warnings
    }

    print("[4/4] Generating patient-friendly explanation...")

    explanation = explain_medical_report(result)

    result["explanation"] = explanation.model_dump()

    return result
