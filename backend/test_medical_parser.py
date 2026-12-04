
from backend.services.document_extractor import extract_text_from_pdf
from backend.services.medical_parser import extract_medical_data


PDF_PATH = "sample_reports/sample_report.pdf"


def main():
    print("Step 1: Extracting PDF text...")

    report_text = extract_text_from_pdf(PDF_PATH)

    if report_text.startswith("No readable text found"):
        print(report_text)
        return

    print("PDF text extracted successfully.")

    print("\nStep 2: Sending report to Gemini...")

    result = extract_medical_data(report_text)

    print("\n========== MEDIPATH AI EXTRACTION ==========")

    print(result.model_dump_json(indent=2))

    print("\n========== EXTRACTION COMPLETE ==========")


if __name__ == "__main__":
    main()
