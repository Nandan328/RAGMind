from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import os

load_dotenv()

embedding_model = os.environ.get("EMBEDDING_MODEL")


class Embedding_Model:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.model = SentenceTransformer(embedding_model)
        return cls._instance

    def embed(self, texts: list[str]):
        vectors = self.model.encode(texts)
        return vectors.tolist()

    def embed_query(self, text: str):
        vector = self.model.encode(text)
        return vector
