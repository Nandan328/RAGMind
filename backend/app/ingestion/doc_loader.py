from app.model import Extract_docs
from docx import Document
import io


def load_docx(filename: str, doc_type: str, data: bytes) -> list[Extract_docs]:
    reader = Document(io.BytesIO(data))

    docs = []

    for i, para in enumerate(reader.paragraphs, start=1):
        text = para.text.strip()

        if not text:
            continue

        docs.append(
            Extract_docs(
                text=text,
                metadata={
                    "source": filename,
                    "paragraph_no": i,
                    "doc_type": doc_type,
                },
            )
        )

    return docs
