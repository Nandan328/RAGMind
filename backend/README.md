# RAGMind Backend

FastAPI backend for the RAGMind application, powered by LangChain, ChromaDB, Sentence Transformers, and PostgreSQL.

## Prerequisites

- Python 3.12+
- Docker & Docker Compose (optional, for containerized setup)

## Environment Variables

Create a `.env` file in `backend/` (used by both local runs and `compose.yml`). Include your configuration such as:

```env
BASE_URL= https://openai.com // your LLM provider URL
API_KEY=your_api_key // your LLM provider API key
LLM_MODEL=gpt-4 // your LLM model
EMBEDDING_MODEL=all-MiniLM-L6-v2 // your embedding model supported by sentence transformers
RERANKING_MODEL=ettin-reranker-17m // your re-ranking model supported by sentence transformers
DATEBASE_URL=postgresql://user:password@localhost:5432/ragmind // your PostgreSQL database URL
FRONTEND_URL=http://localhost:5173 // your frontend URL
jwt_secret=your_jwt_secret // your JWT secret key
RERANK_TOPK=5 // number of top-k results to rerank
SEARCH_TOPK=10 // number of top-k results to search 
```

_(Add any database or LLM provider keys required by your environment.)_

## Running Locally

```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Running with Docker

From the repository root:

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000`.

## API Overview

- **Health check:** `GET /health` → `{"status": "ok"}`
- **API routes:** Mounted under `/api/v1` (`auth`, `collection`, `session`)
- **Interactive docs:** `http://localhost:8000/docs`
