from io import BytesIO
from pathlib import Path

from PyPDF2 import PdfReader
from docx import Document


def extract_resume_text(uploaded_file):
    """
    Extract text from PDF or DOCX resume files.
    """

    extension = Path(uploaded_file.name).suffix.lower()

    uploaded_file.seek(0)
    file_content = uploaded_file.read()
    uploaded_file.seek(0)

    if extension == ".pdf":
        pdf = PdfReader(BytesIO(file_content))
        text = "\n".join(
            page.extract_text() or ""
            for page in pdf.pages
        )

    elif extension == ".docx":
        document = Document(BytesIO(file_content))
        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    else:
        raise ValueError("Only PDF and DOCX files are supported.")

    text = text.strip()

    if not text:
        raise ValueError(
            "No readable text found. The PDF may be scanned or image-based."
        )

    return text
