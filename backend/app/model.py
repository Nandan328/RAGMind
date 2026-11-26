from typing import Any
from pydantic import BaseModel


class Chunk(BaseModel):
    chunk_id: str
    text: str
    metadata: dict[str, Any]


class Extract_docs(BaseModel):
    text: str
    metadata: dict[str, Any]
