from PyPDF2 import PdfReader
from docx import Document

KEYWORDS = [
    "python",
    "sql",
    "machine learning",
    "flask",
    "django",
    "api",
    "html",
    "css",
    "javascript"
]


def extract_pdf_text(filepath):
    text = ""
    reader = PdfReader(filepath)

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text.lower()

    return text


def extract_docx_text(filepath):
    doc = Document(filepath)
    text = ""

    for para in doc.paragraphs:
        text += para.text.lower() + "\n"

    return text


def extract_text(filepath):
    if filepath.lower().endswith(".pdf"):
        return extract_pdf_text(filepath)

    elif filepath.lower().endswith(".docx"):
        return extract_docx_text(filepath)

    return ""


def analyze_resume(filepath):
    text = extract_text(filepath)

    match_count = 0
    feedback = []

    for keyword in KEYWORDS:
        if keyword in text:
            match_count += 1

    score = int((match_count / len(KEYWORDS)) * 100)

    if score < 80:
        feedback.append("Add more technical keywords")
        feedback.append("Improve project descriptions")
        feedback.append("Use measurable achievements")
    else:
        feedback.append("Excellent ATS compatibility")

    return score, feedback, text