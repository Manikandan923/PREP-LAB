from __future__ import annotations

import re
from io import BytesIO
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer
import reportlab

SECTION_LABELS = {
    'summary': 'Professional Summary',
    'skills': 'Technical Skills',
    'projects': 'Projects',
    'experience': 'Experience & Internships',
    'education': 'Education',
    'certifications': 'Certifications',
    'achievements': 'Achievements',
}
TEMPLATES = {'ats', 'modern', 'developer'}
FONT_NAME = 'Helvetica'
FONT_BOLD = 'Helvetica-Bold'
for _font_path in (
    Path('C:/Windows/Fonts/DejaVuSans.ttf'),
    Path('C:/Windows/Fonts/arial.ttf'),
    Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),
    Path(reportlab.__file__).parent / 'fonts' / 'Vera.ttf',
):
    if _font_path.exists() and 'ResumeUnicode' not in pdfmetrics.getRegisteredFontNames():
        try:
            pdfmetrics.registerFont(TTFont('ResumeUnicode', str(_font_path)))
            FONT_NAME = 'ResumeUnicode'
            break
        except (OSError, ValueError):
            continue
for _font_path in (
    Path('C:/Windows/Fonts/DejaVuSans-Bold.ttf'),
    Path('C:/Windows/Fonts/arialbd.ttf'),
    Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
    Path(reportlab.__file__).parent / 'fonts' / 'VeraBd.ttf',
):
    if FONT_NAME == 'ResumeUnicode' and _font_path.exists():
        try:
            pdfmetrics.registerFont(TTFont('ResumeUnicode-Bold', str(_font_path)))
            FONT_BOLD = 'ResumeUnicode-Bold'
            break
        except (OSError, ValueError):
            continue
URL_FIELDS = (
    'linkedin_url', 'github_url', 'portfolio_url',
)


def validate_resume_payload(data: dict[str, Any], template_name: str, section_order: list[str]) -> None:
    if template_name not in TEMPLATES:
        raise ValueError('Unsupported resume template')
    if len(data) > 40:
        raise ValueError('Resume content has too many top-level fields')
    for field in URL_FIELDS:
        validate_optional_url(data.get(field, ''), field)
    for project in data.get('projects', []):
        for field in ('github_url', 'demo_url'):
            validate_optional_url(project.get(field, ''), field)
    for item in data.get('certifications', []):
        validate_optional_url(item.get('credential_url', ''), 'credential_url')
    allowed = set(SECTION_LABELS)
    if len(section_order) != len(set(section_order)) or any(item not in allowed for item in section_order):
        raise ValueError('Section order contains invalid or duplicate entries')
    if len(str(data).encode('utf-8')) > 350_000:
        raise ValueError('Resume content exceeds the allowed size')


def validate_optional_url(value: str, field: str) -> None:
    if not value:
        return
    parsed = urlparse(value)
    if parsed.scheme not in {'http', 'https'} or not parsed.netloc or any(char.isspace() for char in value):
        raise ValueError(f'{field} must be a valid http or https URL')


def build_resume_data(user: Any, profile: Any | None) -> dict[str, Any]:
    education = []
    for item in (profile.education or []) if profile else []:
        education.append({
            'degree': item.get('qualification', ''),
            'specialization': '',
            'institution': item.get('institution', ''),
            'graduation_year': item.get('graduation_year', ''),
            'grade': '',
        })
    raw_skills = list(profile.technical_skills or []) if profile else []
    return {
        'full_name': user.name or '',
        'email': user.email,
        'phone': profile.phone or '' if profile else '',
        'location': profile.location or '' if profile else '',
        'linkedin_url': '',
        'github_url': '',
        'portfolio_url': '',
        'summary': profile.career or '' if profile else '',
        'skills': {
            'programming_languages': [], 'frameworks_libraries': [], 'databases': [],
            'developer_tools': [], 'other': raw_skills,
        },
        'education': education,
        'projects': [],
        'experience': [],
        'certifications': [],
        'achievements': [],
        'included_sections': ['summary', 'skills', 'education', 'projects', 'experience', 'certifications', 'achievements'],
    }


def safe_filename(name: str) -> str:
    stem = re.sub(r'[^A-Za-z0-9_-]+', '_', name.strip()).strip('_')[:80] or 'Resume'
    return f'{stem}_Resume.pdf'


def _escape(value: Any) -> str:
    text = str(value or '')
    return (text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;').replace("'", '&#39;').replace('\n', '<br/>'))


def _linked(value: str, label: str) -> str:
    if not value:
        return ''
    validate_optional_url(value, label)
    return f'<link href="{_escape(value)}" color="#17634a">{_escape(label)}</link>'


def _list_values(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [item.strip() for item in value.split(',') if item.strip()]
    return []


def create_resume_pdf(title: str, template_name: str, section_order: list[str], data: dict[str, Any]) -> bytes:
    validate_resume_payload(data, template_name, section_order)
    stream = BytesIO()
    doc = SimpleDocTemplate(
        stream, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
        topMargin=16*mm, bottomMargin=16*mm, title=title[:160],
        author=str(data.get('full_name') or '')[:120],
    )
    palette = {
        'ats': ('#202a33', '#202a33'),
        'modern': ('#145c4b', '#34443e'),
        'developer': ('#1e4562', '#253d4c'),
    }
    accent, body = palette[template_name]
    base = getSampleStyleSheet()
    name_style = ParagraphStyle('ResumeName', parent=base['Title'], fontName=FONT_BOLD, fontSize=21, leading=25, textColor=colors.HexColor(accent), alignment=TA_CENTER if template_name != 'ats' else TA_LEFT, spaceAfter=4)
    contact_style = ParagraphStyle('ResumeContact', parent=base['Normal'], fontName=FONT_NAME, fontSize=8.5, leading=12, textColor=colors.HexColor(body), alignment=TA_CENTER if template_name != 'ats' else TA_LEFT, spaceAfter=8)
    heading_style = ParagraphStyle('ResumeSection', parent=base['Heading2'], fontName=FONT_BOLD, fontSize=11.5, leading=14, textColor=colors.HexColor(accent), spaceBefore=9, spaceAfter=4, keepWithNext=True)
    item_style = ParagraphStyle('ResumeItem', parent=base['Normal'], fontName=FONT_NAME, fontSize=9, leading=12.5, textColor=colors.HexColor(body), spaceAfter=3)
    item_heading = ParagraphStyle('ResumeItemHeading', parent=item_style, fontName=FONT_BOLD, spaceBefore=3, keepWithNext=True)
    story: list[Any] = []
    full_name = str(data.get('full_name') or '').strip()
    if full_name:
        story.append(Paragraph(_escape(full_name), name_style))
    contacts = [_escape(x) for x in (data.get('email'), data.get('phone'), data.get('location')) if x]
    links = [_linked(data.get('linkedin_url', ''), 'LinkedIn'), _linked(data.get('github_url', ''), 'GitHub'), _linked(data.get('portfolio_url', ''), 'Portfolio')]
    contact_line = ' &nbsp;|&nbsp; '.join(contacts + [link for link in links if link])
    if contact_line:
        story.append(Paragraph(contact_line, contact_style))
    if template_name == 'modern':
        story.append(HRFlowable(width='100%', thickness=1, color=colors.HexColor(accent), spaceAfter=4))

    sections = set(data.get('included_sections') or [])
    for section in section_order:
        if section not in sections:
            continue
        if section == 'summary':
            value = str(data.get('summary') or '').strip()
            if value:
                story.extend([Paragraph(SECTION_LABELS[section].upper(), heading_style), Paragraph(_escape(value), item_style)])
        elif section == 'skills':
            categories = data.get('skills') or {}
            lines = []
            labels = {
                'programming_languages': 'Programming languages', 'frameworks_libraries': 'Frameworks & libraries',
                'databases': 'Databases', 'developer_tools': 'Developer tools', 'other': 'Other skills',
            }
            for key, label in labels.items():
                values = _list_values(categories.get(key))
                if values:
                    lines.append(f'<b>{_escape(label)}:</b> {_escape(", ".join(values))}')
            if lines:
                story.append(Paragraph(SECTION_LABELS[section].upper(), heading_style))
                story.extend(Paragraph(line, item_style) for line in lines)
        elif section == 'education':
            entries = [item for item in data.get('education', []) if any(str(v).strip() for v in item.values())]
            if entries:
                story.append(Paragraph(SECTION_LABELS[section].upper(), heading_style))
                for item in entries:
                    headline = ' · '.join(str(item.get(key) or '').strip() for key in ('degree','specialization','institution') if str(item.get(key) or '').strip())
                    if headline:
                        story.append(Paragraph(f'<b>{_escape(headline)}</b>', item_heading))
                    details = ' · '.join(str(item.get(key) or '').strip() for key in ('graduation_year','grade') if str(item.get(key) or '').strip())
                    if details:
                        story.append(Paragraph(_escape(details), item_style))
        elif section == 'projects':
            entries = [item for item in data.get('projects', []) if any(str(v).strip() for v in item.values())]
            if entries:
                story.append(Paragraph(SECTION_LABELS[section].upper(), heading_style))
                for item in entries:
                    title_text = _escape(item.get('title', 'Project'))
                    urls = [_linked(item.get('github_url',''), 'GitHub'), _linked(item.get('demo_url',''), 'Demo')]
                    if any(urls):
                        title_text += ' &nbsp; ' + ' · '.join(url for url in urls if url)
                    story.append(Paragraph(f'<b>{title_text}</b>', item_heading))
                    if item.get('description'):
                        story.append(Paragraph(_escape(item['description']), item_style))
                    technologies = _list_values(item.get('technologies'))
                    if technologies:
                        story.append(Paragraph(f'<b>Technologies:</b> {_escape(", ".join(technologies))}', item_style))
                    for label, key in (('Responsibilities','responsibilities'),('Outcomes','outcomes')):
                        for value in _list_values(item.get(key)):
                            story.append(Paragraph(f'• {_escape(label)}: {_escape(value)}', item_style))
        elif section == 'experience':
            entries = [item for item in data.get('experience', []) if any(str(v).strip() for v in item.values())]
            if entries:
                story.append(Paragraph(SECTION_LABELS[section].upper(), heading_style))
                for item in entries:
                    heading = ' · '.join(str(item.get(key) or '').strip() for key in ('role','organization') if str(item.get(key) or '').strip())
                    dates = ' – '.join(str(item.get(key) or '').strip() for key in ('start_date','end_date') if str(item.get(key) or '').strip())
                    if item.get('current'):
                        dates = f'{dates} – Present' if dates else 'Present'
                    if heading:
                        story.append(Paragraph(f'<b>{_escape(heading)}</b>' + (f' &nbsp; {_escape(dates)}' if dates else ''), item_heading))
                    for key in ('responsibilities','accomplishments'):
                        for value in _list_values(item.get(key)):
                            story.append(Paragraph(f'• {_escape(value)}', item_style))
        elif section == 'certifications':
            entries = [item for item in data.get('certifications', []) if any(str(v).strip() for v in item.values())]
            if entries:
                story.append(Paragraph(SECTION_LABELS[section].upper(), heading_style))
                for item in entries:
                    credential = _linked(item.get('credential_url',''), 'Credential')
                    heading = _escape(item.get('name',''))
                    if credential:
                        heading += f' &nbsp; {credential}'
                    if heading.strip():
                        story.append(Paragraph(f'<b>{heading}</b>', item_heading))
                    detail = ' · '.join(str(item.get(key) or '').strip() for key in ('issuer','issue_date') if str(item.get(key) or '').strip())
                    if detail:
                        story.append(Paragraph(_escape(detail), item_style))
                    for value in _list_values(item.get('achievements')):
                        story.append(Paragraph(f'• {_escape(value)}', item_style))
        elif section == 'achievements':
            values = _list_values(data.get('achievements'))
            if values:
                story.append(Paragraph(SECTION_LABELS[section].upper(), heading_style))
                story.extend(Paragraph(f'• {_escape(value)}', item_style) for value in values)
    if not story:
        story.append(Paragraph(_escape(full_name or 'Resume'), name_style))
        story.append(Paragraph('Add resume content in the editor to complete your document.', item_style))
    doc.build(story)
    return stream.getvalue()
