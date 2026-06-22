"""Export generated cover letters to PDF, DOCX, and text formats."""

import io
import os
import re
from datetime import datetime
from typing import Optional

from docx import Document
from docx.shared import Pt, Inches
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch


class ExportManager:
    """Manage export of cover letters to various formats."""

    @staticmethod
    def to_text(cover_letter: str) -> str:
        """Return plain text cover letter."""
        return cover_letter

    @staticmethod
    def to_docx_bytes(
        cover_letter: str,
        candidate_name: str = "",
        role: str = "",
    ) -> bytes:
        """Generate a DOCX file from the cover letter and return bytes."""
        doc = Document()

        # Set margins
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(1)
            section.bottom_margin = Inches(1)
            section.left_margin = Inches(1)
            section.right_margin = Inches(1)

        # Title
        title = doc.add_paragraph()
        run = title.add_run("Cover Letter")
        run.bold = True
        run.font.size = Pt(16)
        title.alignment = 1  # Center

        # Subtitle
        if candidate_name and role:
            subtitle = doc.add_paragraph()
            run = subtitle.add_run(f"{candidate_name} — {role}")
            run.italic = True
            run.font.size = Pt(11)
            subtitle.alignment = 1

        doc.add_paragraph()

        # Body paragraphs
        for paragraph in cover_letter.split("\n\n"):
            if paragraph.strip():
                p = doc.add_paragraph(paragraph.strip())
                p_format = p.paragraph_format
                p_format.line_spacing = 1.15
                p_format.space_after = Pt(10)

        # Footer with date
        doc.add_paragraph()
        footer = doc.add_paragraph()
        footer_run = footer.add_run(f"Generated on {datetime.now().strftime('%B %d, %Y')}")
        footer_run.font.size = Pt(9)
        footer_run.italic = True
        footer.alignment = 1

        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)
        return buffer.read()

    @staticmethod
    def to_pdf_bytes(
        cover_letter: str,
        candidate_name: str = "",
        role: str = "",
    ) -> bytes:
        """Generate a PDF file from the cover letter and return bytes."""
        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=letter)
        width, height = letter

        margin = 0.75 * inch
        text_width = width - 2 * margin
        y = height - margin

        # Header
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(width / 2, y, "Cover Letter")
        y -= 25

        if candidate_name and role:
            c.setFont("Helvetica-Oblique", 11)
            c.drawCentredString(width / 2, y, f"{candidate_name} — {role}")
            y -= 30
        else:
            y -= 10

        c.setFont("Helvetica", 11)
        line_height = 14

        for paragraph in cover_letter.split("\n\n"):
            if not paragraph.strip():
                continue

            # Wrap text
            words = paragraph.split(" ")
            line = ""
            for word in words:
                test_line = line + word + " "
                if c.stringWidth(test_line, "Helvetica", 11) < text_width:
                    line = test_line
                else:
                    c.drawString(margin, y, line.strip())
                    y -= line_height
                    line = word + " "
                    # New page if needed
                    if y < margin:
                        c.showPage()
                        c.setFont("Helvetica", 11)
                        y = height - margin
            if line:
                c.drawString(margin, y, line.strip())
                y -= line_height

            y -= line_height  # Paragraph spacing

            if y < margin:
                c.showPage()
                c.setFont("Helvetica", 11)
                y = height - margin

        # Footer
        c.setFont("Helvetica-Oblique", 9)
        footer_text = f"Generated on {datetime.now().strftime('%B %d, %Y')}"
        c.drawCentredString(width / 2, margin / 2, footer_text)

        c.save()
        buffer.seek(0)
        return buffer.read()

    @staticmethod
    def get_filename(candidate_name: str, role: str, extension: str) -> str:
        """Generate a clean filename for the exported document."""
        safe_name = re.sub(r"[^\w\s-]", "", candidate_name).strip().replace(" ", "_") or "Candidate"
        safe_role = re.sub(r"[^\w\s-]", "", role).strip().replace(" ", "_") or "Cover_Letter"
        return f"{safe_name}_{safe_role}.{extension}"


def main_export_example():
    """Example usage of the export manager."""
    letter_text = (
        "Dear Hiring Manager,\n\n"
        "I am writing to express my interest in the Data Science Intern position at your organization.\n\n"
        "Sincerely,\n\nNidhi Sanyal"
    )
    manager = ExportManager()
    pdf_bytes = manager.to_pdf_bytes(letter_text, "Nidhi Sanyal", "Data Science Intern")
    docx_bytes = manager.to_docx_bytes(letter_text, "Nidhi Sanyal", "Data Science Intern")
    print(f"PDF size: {len(pdf_bytes)} bytes, DOCX size: {len(docx_bytes)} bytes")


if __name__ == "__main__":
    main_export_example()
