from rank_bm25 import BM25Okapi
import re


def tokenize(text):
    reg_exe = re.compile(r"\w+", re.UNICODE)

    return reg_exe.findall(text.lower())


class BM25_Search:
    def __init__(self):
        self.chunks = []
        self.bm25 = None

    def build(self):
        tokens = [tokenize(chunk["text"]) for chunk in self.chunks]
        self.bm25 = BM25Okapi(tokens)

    def add(self, texts):
        self.chunks.extend(texts)
        self.build()

    def search(self, query, n):     
        tokens = tokenize(query)
        scores = self.bm25.get_scores(tokens)
        ranked = sorted(
            enumerate(scores),
            key=lambda x: x[1],
            reverse=True
        )

        return [(self.chunks[i], score) for i, score in ranked[:n]]
