from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db import model
from app.schema import SessionResponse, QueryRequest, QueryResponse
from app.api.collection import pipelines
from langchain.messages import AIMessage, HumanMessage

router = APIRouter(prefix="/collection", tags=["session"])


@router.post("/{collection_id}/session/new")
async def new_session(
    collection_id: int, name: str, db: Session = Depends(get_db)
) -> SessionResponse:
    session = model.Session(session_name=name, collection_id=collection_id)
    db.add(session)
    db.commit()
    db.refresh(session)
    return SessionResponse(
        id=session.id,
        session_name=session.session_name,
        collection_id=session.collection_id,
    )


@router.get("/{collection_id}/session/all")
async def get_sessions(
    collection_id: int, db: Session = Depends(get_db)
) -> list[SessionResponse]:
    sessions = (
        db.query(model.Session)
        .filter(model.Session.collection_id == collection_id)
        .all()
    )
    return [
        SessionResponse(
            id=session.id,
            session_name=session.session_name,
            collection_id=session.collection_id,
        )
        for session in sessions
    ]


@router.get("/{collection_id}/session/{session_id}")
async def get_session(
    collection_id: int, session_id: int, db: Session = Depends(get_db)
) -> SessionResponse:
    session = (
        db.query(model.Session)
        .filter(
            model.Session.id == session_id, model.Session.collection_id == collection_id
        )
        .first()
    )
    return SessionResponse(
        id=session.id,
        session_name=session.session_name,
        collection_id=session.collection_id,
    )


@router.post("/{collection_id}/session/{session_id}/chat")
async def chat(
    collection_id: int,
    session_id: int,
    query: QueryRequest,
    db: Session = Depends(get_db),
) -> QueryResponse:
    pipeline = pipelines[str(collection_id)]
    try:
        human_message = model.Message(
            role="human", content=query.query, session_id=session_id
        )
        db.add(human_message)
        db.commit()
        db_messages = (
            db.query(model.Message)
            .filter(model.Message.session_id == session_id)
            .order_by(model.Message.created_at)
            .all()
        )
        history = [
            HumanMessage(m.content) if m.role == "human" else AIMessage(m.content)
            for m in db_messages
        ]
        answer = pipeline.ask(query.query, history)

        ai_message = model.Message(role="ai", content=answer, session_id=session_id)
        db.add(ai_message)
        db.commit()
        return QueryResponse(query=query.query, answer=answer)

    except:
        return QueryResponse(
            query=query.query, answer="Error occured while processing query"
        )
