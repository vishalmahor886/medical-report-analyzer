
from langchain_community.document_loaders import PyPDFLoader

def extract_text_from_pdf(pdf_path):
    loader = PyPDFLoader(pdf_path)
    doc = loader.load()
    text = "\n\n".join(page.page_content for page in doc)
    return text
