from langchain_text_splitters import RecursiveCharacterTextSplitter
import uuid

def chunk_docs(docs):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500, chunk_overlap=200, separators=["\n", ". ", " "]
    )

    chunks = []

    for doc in docs:
        for peice in splitter.split_text(doc["text"]):
            text = peice.strip()
            metadata = doc["metadata"]
            id = str(uuid.uuid4())
            chunks.append({"chunk_id": id, "text": text, "metadata": metadata})

    return chunks
