from sqlalchemy.orm import DeclarativeBase, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey, DateTime, func


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "user"
    id = mapped_column(Integer, primary_key=True)
    username = mapped_column(String, unique=True)
    password = mapped_column(String, nullable=False)
    collections = relationship("Collection", back_populates="user")


class Collection(Base):
    __tablename__ = "collection"
    id = mapped_column(Integer, primary_key=True)
    collection_name = mapped_column(String)
    user_id = mapped_column(Integer, ForeignKey("user.id"))
    documents = relationship("Document", back_populates="collection")
    session = relationship("Session", back_populates="collection")
    user = relationship("User", back_populates="collections")


class Document(Base):
    __tablename__ = "documents"
    id = mapped_column(Integer, primary_key=True)
    filename = mapped_column(String, nullable=False)
    collection_id = mapped_column(Integer, ForeignKey("collection.id"))
    collection = relationship("Collection", back_populates="documents")


class Session(Base):
    __tablename__ = "session"
    id = mapped_column(Integer, primary_key=True)
    session_name = mapped_column(String, nullable=False)
    collection_id = mapped_column(Integer, ForeignKey("collection.id"))
    messages = relationship("Message", back_populates="session")
    collection = relationship("Collection", back_populates="session")


class Message(Base):
    __tablename__ = "message"
    id = mapped_column(Integer, primary_key=True)
    role = mapped_column(String, nullable=False)
    content = mapped_column(String, nullable=False)
    session_id = mapped_column(Integer, ForeignKey("session.id"))
    created_at = mapped_column(DateTime, server_default=func.now())
    session = relationship("Session", back_populates="messages")
