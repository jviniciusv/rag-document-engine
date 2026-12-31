import pymupdf
from pathlib import Path

def load_pdf(file_path):

    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    documents = []

    pdf = pymupdf.open(pdf_path)

    for page_number, page in enumerate(pdf):

        content = page.get_text("text").strip()

        if not content:
            continue

        document = {
            "content" : content,
            "metadata" : {
                "source" : pdf_path.name,
                "page" : page_number + 1
            }
        }

        documents.append(document)

    pdf.close()

    return documents