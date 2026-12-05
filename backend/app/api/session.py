from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db import model
from app.schema import SessionResponse, QueryRequest, QueryResponse, MessagesResponse
from app.api.collection import get_or_create_pipeline
from langchain.messages import AIMessage, HumanMessage
from app.middleware.jwt import get_current_user

router = APIRouter(
    prefix="/collection", tags=["session"], dependencies=[Depends(get_current_user)]
)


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
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
        )
    return SessionResponse(
        id=session.id,
        session_name=session.session_name,
        collection_id=session.collection_id,
    )


@router.get("/{collection_id}/session/{session_id}/messages")
async def get_messages(
    session_id: int, db: Session = Depends(get_db)
) -> list[MessagesResponse]:
    messages = (
        db.query(model.Message).filter(model.Message.session_id == session_id).all()
    )
    return [
        MessagesResponse(
            id=message.id,
            role=message.role,
            content=message.content,
            created_at=str(message.created_at),
        )
        for message in messages
    ]


@router.post("/{collection_id}/session/{session_id}/chat")
async def chat(
    collection_id: int,
    session_id: int,
    query: QueryRequest,
    db: Session = Depends(get_db),
) -> StreamingResponse:
    pipeline = get_or_create_pipeline(str(collection_id))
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

        def stream():
            ans = ""
            for token in pipeline.ask(query.query, history):
                ans += token
                yield f"data: {token}\n\n"

            ai_message = model.Message(role="ai", content=ans, session_id=session_id)
            db.add(ai_message)
            db.commit()

        return StreamingResponse(stream(), media_type="text/event-stream")

    except:
        return QueryResponse(
            query=query.query, answer="Error occured while processing query"
        )


@router.delete("/{collection_id}/session/{session_id}")
async def delete_session(session_id: int, db: Session = Depends(get_db)):
    chat_session = (
        db.query(model.Session).filter(model.Session.id == session_id).first()
    )
    if chat_session:
        db.delete(chat_session)
        db.commit()
        return {"message": "Session deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
    )
