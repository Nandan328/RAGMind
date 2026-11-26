from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import os

load_dotenv()

embedding_model = os.environ["embedding_model"]


class Embedding_Model:
    def __init__(self):
        self.model = None

    def _load(self):
        if self.model == None:
            self.model = SentenceTransformer(embedding_model)
        return self.model

    def embed(self, texts:list[str]):
        vectors = self._load().encode(texts)
        return vectors.tolist()

    def embed_query(self, text:str):
        vector = self._load().encode(text)
        return vector
