from sentence_transformers import CrossEncoder
from dotenv import load_dotenv
import os

load_dotenv()

reranking_model = os.environ.get("RERANKING_MODEL")
top_k = os.environ.get("RERANK_TOPK")

class Rerank:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.model = CrossEncoder(reranking_model)
        return cls._instance

    def rank(self, query, results):
        if not results:
            return []

        pairs = [(query, chunk["text"]) for chunk in results]

        scores = self.model.predict(pairs)

        res = zip(results, scores)

        res = sorted(res, key=lambda x: x[1], reverse=True)

        return res[:top_k]
