# pdf_exporter.py
from fpdf import FPDF
import os
import uuid

def save_story_as_pdf(story_text):
    if not os.path.exists("stories"):
        os.makedirs("stories")
    filename = f"stories/story_{uuid.uuid4().hex[:8]}.pdf"
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    for line in story_text.split("\n"):
        pdf.multi_cell(0, 10, line)
    pdf.output(filename)
    return filename
