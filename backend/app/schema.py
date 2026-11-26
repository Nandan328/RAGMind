from pydantic import BaseModel


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    query: str
    answer: str


class UploadResponse(BaseModel):
    filename: str
    message: str


class UploadRequest(BaseModel):
    filename: str
    filetype: str
