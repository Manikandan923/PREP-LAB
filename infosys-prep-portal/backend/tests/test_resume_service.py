from io import BytesIO

import pytest
from pypdf import PdfReader

from app.services.resume_service import create_resume_pdf, safe_filename, validate_resume_payload


def make_content():
    return {
        'full_name': 'Test Resume User',
        'email': 'test@example.com',
        'phone': '',
        'location': 'Helsinki',
        'linkedin_url': 'https://linkedin.com/in/test',
        'github_url': 'https://github.com/test',
        'portfolio_url': '',
        'summary': 'Software developer with experience building maintainable applications.',
        'skills': {
            'programming_languages': ['Python'],
            'frameworks_libraries': ['FastAPI'],
            'databases': ['MySQL'],
            'developer_tools': ['Git'],
            'other': [],
        },
        'education': [],
        'projects': [
            {
                'title': f'Project {index}',
                'description': 'A long project description with concrete user-provided details. ' * 5,
                'technologies': ['Python', 'Vue'],
                'responsibilities': ['Implemented a feature'],
                'outcomes': ['Delivered a working feature'],
                'github_url': 'https://github.com/test/project',
                'demo_url': '',
            }
            for index in range(30)
        ],
        'experience': [],
        'certifications': [],
        'achievements': ['Completed a capstone project'],
        'included_sections': ['summary', 'skills', 'projects', 'education', 'achievements'],
    }


def test_ats_pdf_is_a4_selectable_text_and_supports_page_breaks():
    data = make_content()
    pdf = create_resume_pdf('Test Resume', 'ats', ['summary', 'skills', 'projects', 'education', 'achievements'], data)
    reader = PdfReader(BytesIO(pdf))
    assert tuple(round(value) for value in reader.pages[0].mediabox[2:]) == (595, 842)
    assert len(reader.pages) > 1
    extracted = ' '.join(page.extract_text() or '' for page in reader.pages)
    assert 'Test Resume User' in extracted
    assert 'Project 29' in extracted
    assert 'Professional Summary' in extracted


def test_section_exclusion_is_reflected_in_pdf():
    data = make_content()
    data['included_sections'] = ['skills']
    pdf = create_resume_pdf('Test Resume', 'modern', ['summary', 'skills', 'projects'], data)
    text = ' '.join(page.extract_text() or '' for page in PdfReader(BytesIO(pdf)).pages)
    assert 'TECHNICAL SKILLS' in text
    assert 'PROFESSIONAL SUMMARY' not in text
    assert 'Project 0' not in text


def test_all_templates_render_a_pdf():
    data = make_content()
    for template in ('ats', 'modern', 'developer'):
        pdf = create_resume_pdf('Test Resume', template, ['summary', 'skills'], data)
        assert pdf.startswith(b'%PDF')
        assert len(PdfReader(BytesIO(pdf)).pages) >= 1


def test_unsafe_urls_and_invalid_section_order_are_rejected():
    data = make_content()
    data['github_url'] = 'javascript:alert(1)'
    with pytest.raises(ValueError):
        validate_resume_payload(data, 'ats', ['summary'])
    data['github_url'] = ''
    with pytest.raises(ValueError):
        validate_resume_payload(data, 'ats', ['summary', 'summary'])


def test_download_filename_is_sanitized():
    assert safe_filename('A Name/Resume') == 'A_Name_Resume.pdf'
    assert safe_filename('') == 'Resume_Resume.pdf'
