from sentence_transformers import CrossEncoder
from dotenv import load_dotenv
import os

load_dotenv()

reranking_model = os.environ["reranking_model"]

class Rerank:
    def __init__(self):
        self.model = CrossEncoder(reranking_model)

    def rank(self, query, results, top_k):
        if not results:
            return []

        pairs = [(query, chunk["text"]) for chunk in results]

        scores = self.model.predict(pairs)

        res = zip(results, scores)

        res = sorted(res, key=lambda x: x[1], reverse=True)

        return res[:top_k]
