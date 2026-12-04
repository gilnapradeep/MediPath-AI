
from backend.services.document_extractor import extract_text_from_pdf

pdf_path = "sample_reports/sample_report.pdf"

text = extract_text_from_pdf(pdf_path)

print("\n========== EXTRACTED MEDICAL REPORT ==========\n")
print(text)
