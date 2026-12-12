from app.retrieval.reranking import Rerank
from dotenv import load_dotenv
import os

load_dotenv()

n = os.environ.get("SEARCH_TOPN")


class Hybrid_Search:
    def __init__(self, bm25, store):
        self.vector_search = store
        self.bm25 = bm25
        self.rerank = Rerank()
        self.top_k = 5

    def search(self, name, query):

        bm25_res = self.bm25.search(query, n)
        vd_res = self.vector_search.search(name, query, n)

        str_vd = []
        for chunk_id, text, metadata, dis in zip(
            vd_res["ids"][0],
            vd_res["documents"][0],
            vd_res["metadatas"][0],
            vd_res["distances"][0],
        ):
            str_vd.append(
                {
                    "chunk_id": chunk_id,
                    "text": text,
                    "metadata": metadata,
                    "distance": dis,
                }
            )
        str_bm25 = []
        for chunk, dis in bm25_res:
            str_bm25.append(
                {
                    "chunk_id": chunk.chunk_id,
                    "text": chunk.text,
                    "metadata": chunk.metadata,
                    "distance": float(dis),
                }
            )

        scores = {}
        docs = {}
        str_vd = sorted(str_vd, key=lambda x: x["distance"])
        str_bm25 = sorted(str_bm25, key=lambda x: x["distance"], reverse=True)

        for rank, chunk in enumerate(str_vd, start=1):
            docs[chunk["chunk_id"]] = chunk
            scores[chunk["chunk_id"]] = 1 / (60 + rank)

        for rank, chunk in enumerate(str_bm25, start=1):
            docs[chunk["chunk_id"]] = chunk
            scores[chunk["chunk_id"]] = scores.get(chunk["chunk_id"], 0.0) + (
                1 / (60 + rank)
            )

        ranked_ids = sorted(scores.keys(), key=lambda cid: scores[cid], reverse=True)
        result = [docs[id] for id in ranked_ids[:n]]

        reranked_results = self.rerank.rank(query, result)

        return reranked_results
