from app.model import Extract_docs


def load_txt_md(filename: str, doc_type: str, data: bytes) -> list[Extract_docs]:
    text = data.decode("utf-8", errors="replace")
    if not text.strip():
        return []
    metadata = {"source": filename, "doc_type": doc_type}

    return [Extract_docs(text=text, metadata=metadata)]
