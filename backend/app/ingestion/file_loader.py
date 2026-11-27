from app.ingestion.doc_loader import load_docx
from app.ingestion.pdf_loader import load_pdf
from app.ingestion.txt_md_loader import load_txt_md
from app.model import Extract_docs


def load_file(filename: str, data: bytes) -> list[Extract_docs]:
    doc_type = filename.split(".")[-1].lower()
    docs = []
    if doc_type == "md" or doc_type == "txt":
        docs = load_txt_md(filename, doc_type, data)
    elif doc_type == "pdf":
        docs = load_pdf(filename, doc_type, data)
    elif doc_type == "docx":
        docs = load_docx(filename, doc_type, data)
    else:
        print("Format not accepted")
    return docs
