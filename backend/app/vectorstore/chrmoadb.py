import chromadb
from app.embeddings.embedding_model import Embedding_Model
from app.model import Chunk


class ChromaDB:
    def __init__(self):
        self.client = chromadb.PersistentClient(path="./chroma_db")
        self.embedding_model = Embedding_Model()

    def create_collection(self, name):
        collection = self.client.get_or_create_collection(
            name=name, metadata={"hnsw:space": "cosine"}
        )
        return collection

    def get_chunks(self, name):
        chunks = []
        collection = self.client.get_collection(name=name)
        results = collection.get(include=["documents", "metadatas"])

        ids = results.get("ids") or []
        documents = results.get("documents") or []
        metadatas = results.get("metadatas") or []

        chunks: list[Chunk] = []
        for chunk_id, text, meta in zip(ids, documents, metadatas):
            if text is None:
                continue
            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    text=text,
                    metadata=meta or {},
                )
            )
        return chunks

    def insert(self, name, chunks: list[Chunk], vectors):

        docs = [chunk.text for chunk in chunks]
        metadata = [chunk.metadata for chunk in chunks]
        ids = [chunk.chunk_id for chunk in chunks]

        if not (len(docs) == len(metadata) == len(vectors)):
            raise ValueError("Documents, metadata and vectors must have equal lengths")
        try:
            collection = self.client.get_collection(name)
        except:
            collection = self.create_collection(name)

        collection.upsert(
            ids=ids, documents=docs, embeddings=vectors, metadatas=metadata
        )

    def search(self, name, query, n=5):

        query_embedding = self.embedding_model.embed_query(query)

        collection = self.create_collection(name)

        results = collection.query(query_embeddings=[query_embedding], n_results=n)

        return results

    def delete_collection(self, name):
        try:
            self.client.delete_collection(name=name)
            return True
        except Exception as e:
            print(f"Error deleting collection: {e}")
            return False
