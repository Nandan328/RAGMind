from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, collection, session
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()
frontendurl = os.environ.get("FRONTEND_URL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontendurl],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router, prefix="/api/v1")
app.include_router(collection.router, prefix="/api/v1")
app.include_router(session.router, prefix="/api/v1")


@app.get("/health")
def health():
    return {"status": "ok"}
