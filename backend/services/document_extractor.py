
import pymupdf


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from a medical PDF report.
    """

    try:
        document = pymupdf.open(file_path)

        extracted_pages = []

        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text("text")

            if page_text.strip():
                extracted_pages.append(
                    f"\n--- Page {page_number} ---\n{page_text}"
                )

        document.close()

        extracted_text = "\n".join(extracted_pages)

        if not extracted_text.strip():
            return (
                "No readable text found. "
                "This PDF may be scanned and require OCR."
            )

        return extracted_text

    except Exception as error:
        raise RuntimeError(
            f"Unable to extract PDF text: {error}"
        )
