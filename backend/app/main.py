from fastapi import FastAPI
from app.api import auth, collection, session

app = FastAPI()
app.include_router(auth.router, prefix="/api/v1")
app.include_router(collection.router, prefix="/api/v1")
app.include_router(session.router, prefix="/api/v1")


@app.get("/health")
def health():
    return {"status": "ok"}
