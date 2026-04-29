from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os


def generate_ai_resume(old_text):
    return rewrite_resume_ai(old_text)


def rewrite_resume_ai(old_text):
    lines = old_text.splitlines()

    skills = [
        "Python",
        "Flask",
        "SQL",
        "REST APIs",
        "Machine Learning",
        "Data Structures"
    ]

    return f"""
PROFESSIONAL SUMMARY
Motivated software developer with strong backend and problem-solving skills.

SKILLS
{', '.join(skills)}

PROJECTS
- Resume Analyzer with ATS Scoring
- AI Resume Generator
- Dashboard Analytics Module

EXPERIENCE
- Built scalable backend applications
- Improved ATS score using keyword optimization
- Developed Flask-based production web applications

SOURCE DETAILS
{chr(10).join(lines[:15])}
"""


def export_pdf_resume(content, filepath="generated_resume.pdf"):
    filepath = os.path.abspath(filepath)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    y = height - 50

    for line in content.split("\n"):
        if line.strip():
            c.drawString(50, y, line[:100])
            y -= 20

        if y < 50:
            c.showPage()
            y = height - 50

    c.save()

    return filepath