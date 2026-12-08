from pydantic import BaseModel


class User(BaseModel):
    id: int
    username: str

class AuthRequest(BaseModel):
    username: str
    password: str


class AuthResponse(BaseModel):
    id: int
    username: str
    token: str
    message: str

class CollectionResponse(BaseModel):
    id: int
    collection_name: str
    user_id: int

class CreateCollectionRequest(BaseModel):
    collection_name: str

class SessionResponse(BaseModel):
    id: int
    session_name: str
    collection_id: int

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

class MessagesResponse(BaseModel):
    id: int
    role: str
    content: str
    created_at: str