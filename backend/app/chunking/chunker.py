from langchain_text_splitters import RecursiveCharacterTextSplitter
import uuid
from app.model import Chunk, Extract_docs


def chunk_docs(docs: list[Extract_docs]) -> list[Chunk]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500, chunk_overlap=200, separators=["\n", ". ", " "]
    )

    chunks = []

    for doc in docs:
        for peice in splitter.split_text(doc.text):
            text = peice.strip()
            metadata = doc.metadata
            id = str(uuid.uuid4())
            chunks.append(Chunk(chunk_id=id, text=text, metadata=metadata))

    return chunks
