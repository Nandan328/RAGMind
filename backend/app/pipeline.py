from app.embeddings.embedding_model import Embedding_Model
from app.llm.client import get_client
from app.vectorstore.chrmoadb import ChromaDB
from app.retrieval.keyword_search import BM25_Search
from app.ingestion.pdf_loader import load_pdf
from app.chunking.chunker import chunk_docs
from app.retrieval.hybrid import Hybrid_Search
from app.llm.prompts import build_prompt


class Pipeline:

    def __init__(self):
        self.e_model = Embedding_Model()
        self.v_db = ChromaDB()
        self.bm25 = BM25_Search()
        self.hybrid_search = Hybrid_Search(self.bm25, self.v_db)
        self.llm = get_client()
        self.collection = ""

    def add_document(self, file_path, filename):
        try:
            with open(file_path, "rb") as f:
                data = f.read()
                docs = load_pdf(filename, data)
                chunks = chunk_docs(docs)
                texts = [chunk["text"] for chunk in chunks]
                vectors = self.e_model.embed(texts)
                self.collection = filename
                self.v_db.insert(filename, chunks, vectors)
                self.bm25.add(chunks)
        except FileNotFoundError:
            print(f"{filename} on found at location {file_path}")
        except PermissionError:
            print(f"{filename} is password protected")
        except Exception as e:
            print("Error ", e)

    def ask(self, query):
        if self.collection == "":
            return "Please upload a document"
        context = self.hybrid_search.search(self.collection, query, 5)
        prompt = build_prompt(query, context)
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except:
            print("LLM is offline")
            return []
