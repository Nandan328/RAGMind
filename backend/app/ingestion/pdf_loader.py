from pypdf import PdfReader
import io
from app.model import Extract_docs


def load_pdf(filename: str, doc_type: str, data: bytes) -> list[Extract_docs]:
    reader = PdfReader(io.BytesIO(data))
    docs = []
    try:
        for index, page in enumerate(reader.pages, start=1):
            text = page.extract_text()
            metadata = {"pageno": index, "source": filename, "doc_type": doc_type}
            if text:
                docs.append(Extract_docs(text=text, metadata=metadata))
    except:
        print("Error")

    return docs
