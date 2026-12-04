
import json

from backend.services.report_pipeline import (
    process_medical_report
)


PDF_PATH = "sample_reports/sample_report.pdf"


def main():
    print("Starting MediPath AI pipeline...")

    result = process_medical_report(PDF_PATH)

    print("\n========== MEDIPATH AI REPORT ==========\n")

    print(json.dumps(result, indent=2))

    print("\n========== PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    main()
