
from backend.schemas.medical_report import (
    MedicalObservation,
    MedicalReportExtraction
)

from backend.services.range_analyzer import (
    analyze_medical_report
)


sample_report = MedicalReportExtraction(
    report_type="Complete Blood Count (CBC)",
    observations=[
        MedicalObservation(
            test_name="Hemoglobin",
            value="13.5",
            unit="g/dL",
            reference_range="12-16 g/dL",
            source_text="Hemoglobin: 13.5 g/dL",
        ),
        MedicalObservation(
            test_name="WBC",
            value="7500",
            unit="cells/uL",
            reference_range="4000-11000 cells/uL",
            source_text="WBC: 7500 cells/uL",
        ),
        MedicalObservation(
            test_name="Platelets",
            value="500000",
            unit="cells/uL",
            reference_range="150000-450000 cells/uL",
            source_text="Platelets: 500000 cells/uL",
        )
    ]
)

results = analyze_medical_report(sample_report)

print("\n========== MEDIPATH AI RANGE ANALYSIS ==========\n")

for result in results:
    print(f"Test: {result['test_name']}")
    print(f"Value: {result['value']} {result['unit']}")
    print(f"Reference range: {result['reference_range']}")
    print(f"Status: {result['status']}")
    print(f"Explanation: {result['explanation']}")
    print("-" * 50)
