import re
import spacy

# Load spaCy English model
nlp = spacy.load('en_core_web_sm')

# Predefined skills to search for
SKILLS_DB = ['Python', 'Java', 'C', 'C++', 'Flask', 'Django', 'SQL', 'HTML', 'CSS', 'JavaScript']

# Education keywords
EDUCATION_DB = ['B.Tech', 'M.Tech', 'B.Sc', 'M.Sc', 'MBA', 'BCA', 'MCA']

def extract_text(file):
    filename = file.filename.lower()
    
    if filename.endswith('.pdf'):
        import pdfplumber
        text = ''
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + ' '
        return text

    elif filename.endswith('.docx'):
        from docx import Document
        text = ''
        doc = Document(file)
        for para in doc.paragraphs:
            text += para.text + ' '
        return text

    elif filename.endswith('.txt'):
        # decode only txt files
        return file.read().decode('utf-8')

    else:
        # unsupported file type
        return ''

def extract_resume(file):
    text = extract_text(file)

    # Extract email using regex
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email_matches = re.findall(email_pattern, text)
    email = email_matches[0] if email_matches else 'Not found'

    # Extract skills
    skills_found = [skill for skill in SKILLS_DB if skill.lower() in text.lower()]

    # Extract name using spaCy (first PERSON entity)
    doc = nlp(text)
    name = 'Not found'
    for ent in doc.ents:
        if ent.label_ == 'PERSON':
            name = ent.text
            break

    # Extract education
    education_found = [edu for edu in EDUCATION_DB if edu in text]

    return {
        'Name': name,
        'Email': email,
        'Skills': skills_found,
        'Education': ', '.join(education_found) if education_found else 'Not found'
    }