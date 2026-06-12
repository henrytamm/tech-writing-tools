# Resume PDF Generator

A Python script that generates a clean, single-page resume PDF from structured data. No LaTeX, no Word, no fighting with margins — just edit a dictionary and run the script.

## Why

- **Version-controlled resumes** — your resume lives in code, not a binary .docx file
- **Consistent formatting** — change a color or font size in one place, it applies everywhere
- **One page guaranteed** — the layout is designed to fit on a single letter-size page
- **No dependencies beyond Python** — just `reportlab` (pure Python, no system libraries needed)

## Usage

```bash
pip install reportlab

# Edit RESUME_DATA in generate_resume.py with your info, then:
python generate_resume.py

# Custom output path
python generate_resume.py --output ~/Desktop/my_resume.pdf
```

## Customization

### Content

Edit the `RESUME_DATA` dictionary at the top of `generate_resume.py`:

```python
RESUME_DATA = {
    "name": "Your Name",
    "subtitle": "Your Title | Your Specialty",
    "contact": { ... },
    "skills": [ ... ],
    "published_work": [ ... ],
    "experience": [ ... ],
    "education": [ ... ],
}
```

### Style

Adjust the `COLORS` and `MARGINS` constants:

```python
COLORS = {
    "accent": HexColor('#1a5276'),     # Navy blue — headers and links
    "text": HexColor('#2d2d2d'),       # Body text
    "secondary": HexColor('#444444'),  # Subtitles and dates
    "divider": HexColor('#cccccc'),    # Section divider lines
}
```

### Sections

Each section is conditionally rendered — if a key is missing or empty in `RESUME_DATA`, that section is skipped. You can add/remove sections by editing the `generate_pdf()` function.

## Output

Produces a single-page PDF with:
- Clean header with name, title, and contact links
- Compact skills grid
- Published work with clickable links
- Work experience with right-aligned dates
- Education section

All links in the PDF are clickable (LinkedIn, GitHub, published articles, etc.).
