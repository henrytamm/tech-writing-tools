#!/usr/bin/env python3
"""
Resume PDF Generator

Generates a clean, single-page resume PDF from structured data using ReportLab.
Customize the RESUME_DATA dictionary and style constants to match your content and preferences.

Usage:
    python generate_resume.py                    # Outputs resume.pdf in current directory
    python generate_resume.py --output my.pdf    # Custom output path

Requirements:
    pip install reportlab
"""

import argparse
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT


# ─── RESUME DATA ─────────────────────────────────────────────────────────────
# Edit this section with your information.

RESUME_DATA = {
    "name": "Your Name",
    "subtitle": "Your Title | Your Specialty",
    "contact": {
        "phone": "555-123-4567",
        "email": "you@example.com",
        "location": "City, State",
        "links": [
            {"label": "LinkedIn", "url": "https://linkedin.com/in/yourname"},
            {"label": "GitHub", "url": "https://github.com/yourname"},
            {"label": "Portfolio", "url": "https://yoursite.com"},
        ],
    },
    "skills": [
        ("Category One:", "Skill A, Skill B, Skill C, Skill D"),
        ("Category Two:", "Skill E, Skill F, Skill G"),
        ("Category Three:", "Skill H, Skill I, Skill J"),
    ],
    "published_work": [
        {
            "title": "Project or Publication Title",
            "url": "https://example.com/your-work",
            "description": "Brief description of what this is and what you contributed.",
        },
    ],
    "experience": [
        {
            "title": "Job Title",
            "company": "Company Name",
            "location": "City, State",
            "dates": "Jan 2024 – Present",
            "bullets": [
                "Accomplishment with measurable impact.",
                "Another achievement demonstrating your skills.",
                "Third bullet showing collaboration or ownership.",
            ],
        },
        {
            "title": "Previous Role",
            "company": "Previous Company",
            "location": "City, State",
            "dates": "Jun 2022 – Dec 2023",
            "bullets": [
                "What you did and the result.",
                "Another accomplishment.",
            ],
        },
    ],
    "education": [
        {
            "program": "Degree or Program Name",
            "institution": "School or Institution",
            "dates": "2020 - 2022",
        },
    ],
}


# ─── STYLE CONFIGURATION ─────────────────────────────────────────────────────
# Adjust colors, fonts, and spacing here.

COLORS = {
    "accent": HexColor('#1a5276'),       # Section titles, name, links
    "text": HexColor('#2d2d2d'),         # Body text
    "secondary": HexColor('#444444'),    # Subtitles, descriptions
    "divider": HexColor('#cccccc'),      # Section divider lines
}

MARGINS = {
    "left": 0.5 * inch,
    "right": 0.5 * inch,
    "top": 0.4 * inch,
    "bottom": 0.4 * inch,
}


# ─── PDF GENERATION ──────────────────────────────────────────────────────────

def build_styles():
    """Create all paragraph styles used in the resume."""
    return {
        "name": ParagraphStyle(
            'Name', fontName='Helvetica-Bold', fontSize=20, leading=24,
            alignment=TA_CENTER, textColor=COLORS['accent'], spaceAfter=2,
        ),
        "subtitle": ParagraphStyle(
            'Subtitle', fontName='Helvetica', fontSize=10.5, leading=13,
            alignment=TA_CENTER, textColor=COLORS['secondary'], spaceAfter=3,
        ),
        "contact": ParagraphStyle(
            'Contact', fontName='Helvetica', fontSize=8.5, leading=11,
            alignment=TA_CENTER, textColor=COLORS['secondary'], spaceAfter=6,
        ),
        "section_title": ParagraphStyle(
            'SectionTitle', fontName='Helvetica-Bold', fontSize=10, leading=13,
            textColor=COLORS['accent'], spaceBefore=7, spaceAfter=3,
        ),
        "body": ParagraphStyle(
            'Body', fontName='Helvetica', fontSize=9, leading=11.5,
            textColor=COLORS['text'], spaceAfter=1.5,
        ),
        "bullet": ParagraphStyle(
            'Bullet', fontName='Helvetica', fontSize=9, leading=11.5,
            textColor=COLORS['text'], leftIndent=12, bulletIndent=4, spaceAfter=1.5,
        ),
        "job_title": ParagraphStyle(
            'JobTitle', fontName='Helvetica-Bold', fontSize=9.5, leading=12,
            textColor=COLORS['text'],
        ),
        "job_date": ParagraphStyle(
            'JobDate', fontName='Helvetica', fontSize=9, leading=12,
            textColor=COLORS['secondary'], alignment=TA_RIGHT,
        ),
        "company": ParagraphStyle(
            'Company', fontName='Helvetica-Oblique', fontSize=9, leading=11.5,
            textColor=COLORS['secondary'],
        ),
        "company_loc": ParagraphStyle(
            'CompanyLoc', fontName='Helvetica', fontSize=9, leading=11.5,
            textColor=COLORS['secondary'], alignment=TA_RIGHT,
        ),
        "pub_title": ParagraphStyle(
            'PubTitle', fontName='Helvetica-Bold', fontSize=9, leading=11.5,
            textColor=COLORS['accent'], spaceAfter=0.5,
        ),
        "pub_desc": ParagraphStyle(
            'PubDesc', fontName='Helvetica', fontSize=8.5, leading=11,
            textColor=COLORS['secondary'], spaceAfter=4,
        ),
        "edu": ParagraphStyle(
            'Education', fontName='Helvetica', fontSize=9, leading=12,
            textColor=COLORS['text'], spaceAfter=2,
        ),
    }


def generate_pdf(output_path):
    """Generate the resume PDF."""
    PAGE_WIDTH, _ = letter
    avail_width = PAGE_WIDTH - MARGINS['left'] - MARGINS['right']

    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=MARGINS['left'],
        rightMargin=MARGINS['right'],
        topMargin=MARGINS['top'],
        bottomMargin=MARGINS['bottom'],
    )

    styles = build_styles()
    story = []
    data = RESUME_DATA

    # ── Header ──
    story.append(Paragraph(data['name'], styles['name']))
    story.append(Paragraph(data['subtitle'], styles['subtitle']))

    contact = data['contact']
    contact_parts = [contact['phone'], contact['email'], contact['location']]
    for link in contact.get('links', []):
        contact_parts.append(
            f'<a href="{link["url"]}" color="{COLORS["accent"]}">{link["label"]}</a>'
        )
    story.append(Paragraph(' &bull; '.join(contact_parts), styles['contact']))
    story.append(HRFlowable(width="100%", thickness=1.5, color=COLORS['accent'], spaceAfter=6))

    # ── Skills ──
    if data.get('skills'):
        story.append(Paragraph("TECHNICAL SKILLS", styles['section_title']))
        story.append(HRFlowable(width="100%", thickness=0.5, color=COLORS['divider'], spaceAfter=4))
        for label, value in data['skills']:
            story.append(Paragraph(f'<b>{label}</b> {value}', styles['body']))
        story.append(Spacer(1, 2))

    # ── Published Work ──
    if data.get('published_work'):
        story.append(Paragraph("PUBLISHED WORK", styles['section_title']))
        story.append(HRFlowable(width="100%", thickness=0.5, color=COLORS['divider'], spaceAfter=4))
        for pub in data['published_work']:
            title_text = pub['title']
            if pub.get('url'):
                title_text = f'<a href="{pub["url"]}" color="{COLORS["accent"]}">{pub["title"]}</a>'
            story.append(Paragraph(title_text, styles['pub_title']))
            story.append(Paragraph(pub['description'], styles['pub_desc']))

    # ── Experience ──
    if data.get('experience'):
        story.append(Paragraph("WORK EXPERIENCE", styles['section_title']))
        story.append(HRFlowable(width="100%", thickness=0.5, color=COLORS['divider'], spaceAfter=4))

        for i, job in enumerate(data['experience']):
            # Job header row
            header_table = Table(
                [[Paragraph(job['title'], styles['job_title']),
                  Paragraph(job['dates'], styles['job_date'])]],
                colWidths=[avail_width * 0.65, avail_width * 0.35],
            )
            header_table.setStyle(TableStyle([
                ('VALIGN', (0, 0), (-1, -1), 'BOTTOM'),
                ('LEFTPADDING', (0, 0), (-1, -1), 0),
                ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                ('TOPPADDING', (0, 0), (-1, -1), 0),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
            ]))
            story.append(header_table)

            # Company row
            company_table = Table(
                [[Paragraph(job['company'], styles['company']),
                  Paragraph(job['location'], styles['company_loc'])]],
                colWidths=[avail_width * 0.65, avail_width * 0.35],
            )
            company_table.setStyle(TableStyle([
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('LEFTPADDING', (0, 0), (-1, -1), 0),
                ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                ('TOPPADDING', (0, 0), (-1, -1), 0),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
            ]))
            story.append(company_table)

            # Bullets
            for bullet in job['bullets']:
                story.append(Paragraph(f'•  {bullet}', styles['bullet']))

            # Space between jobs
            if i < len(data['experience']) - 1:
                story.append(Spacer(1, 5))

    # ── Education ──
    if data.get('education'):
        story.append(Paragraph("EDUCATION", styles['section_title']))
        story.append(HRFlowable(width="100%", thickness=0.5, color=COLORS['divider'], spaceAfter=4))
        for edu in data['education']:
            story.append(Paragraph(
                f'<b>{edu["program"]}</b> &bull; {edu["institution"]} &nbsp;&nbsp; {edu["dates"]}',
                styles['edu']
            ))

    # Build
    doc.build(story)
    print(f"Resume generated: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a single-page resume PDF")
    parser.add_argument("--output", "-o", default="resume.pdf", help="Output PDF path")
    args = parser.parse_args()
    generate_pdf(args.output)
