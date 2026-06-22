"""Generate a PDF project report from the markdown report file."""

import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_CENTER, TA_LEFT


def markdown_to_pdf(markdown_path: str, pdf_path: str):
    """Convert a simple markdown report to PDF using ReportLab Platypus."""
    with open(markdown_path, "r", encoding="utf-8") as f:
        content = f.read()

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=inch,
        leftMargin=inch,
        topMargin=inch,
        bottomMargin=inch,
    )

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    title_style.alignment = TA_CENTER
    heading_style = styles["Heading2"]
    body_style = styles["BodyText"]
    body_style.alignment = TA_LEFT
    body_style.spaceAfter = 8
    body_style.leading = 16

    story = []

    lines = content.splitlines()
    for line in lines:
        stripped = line.strip()
        if not stripped:
            story.append(Spacer(1, 6))
            continue

        if stripped.startswith("# "):
            story.append(Paragraph(stripped[2:], title_style))
            story.append(Spacer(1, 8))
        elif stripped.startswith("## "):
            story.append(Paragraph(stripped[3:], heading_style))
            story.append(Spacer(1, 6))
        elif stripped.startswith("### "):
            story.append(Paragraph(stripped[4:], heading_style))
            story.append(Spacer(1, 4))
        elif stripped.startswith("- "):
            story.append(Paragraph("• " + stripped[2:], body_style))
        elif stripped.startswith("| ") and stripped.endswith(" |"):
            # Skip markdown table separators, render data rows as text
            if "---" in stripped or "Technology" in stripped:
                continue
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if len(cells) >= 2:
                story.append(Paragraph(f"<b>{cells[0]}</b>: {cells[1]}", body_style))
        elif stripped.startswith("```"):
            continue
        else:
            story.append(Paragraph(stripped, body_style))

    doc.build(story)
    print(f"PDF generated: {pdf_path}")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    md_path = os.path.join(base_dir, "reports", "project_report.md")
    pdf_path = os.path.join(base_dir, "reports", "project_report.pdf")
    markdown_to_pdf(md_path, pdf_path)
