import PyPDF2
import re

def summarize_uploaded_pdf(file_path):
    text = ""
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages[:5]:  # Read first 5 pages only
            text += page.extract_text()

    text = re.sub(r'\s+', ' ', text)
    sentences = text.split('.')

    intro = sentences[0] if len(sentences) > 0 else "Introduction not found."
    methodology = sentences[1] if len(sentences) > 1 else "Methodology details not found."
    conclusion = sentences[2] if len(sentences) > 2 else "Conclusion not found."

    return {
        "intro": intro.strip(),
        "methodology": methodology.strip(),
        "conclusion": conclusion.strip()
    }
