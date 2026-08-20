import pypdf


def extract_text_from_pdf(file_path):
    reader = pypdf.PdfReader(file_path)
    return "\n".join(page.extract_text() for page in reader.pages)
