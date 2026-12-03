from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schema import AuthRequest, AuthResponse
from app.db.session import get_db
from app.db.model import User
from app.middleware.jwt import create_jwt_token
import bcrypt

router = APIRouter(prefix="/auth", tags=["auth"])


def hash_password(password: str, rounds: int = 12) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=rounds)
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_bytes.decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))


@router.post("/signup")
async def signup(request: AuthRequest, db: Session = Depends(get_db)) -> AuthResponse:
    username = request.username
    password = request.password
    if username == "" or password == "":
        return AuthResponse(
            username="", message="Username and Password must not be empty"
        )
    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        return AuthResponse(username="", message="User already exists")
    hashed_password = hash_password(password)
    user = User(username=username, password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    token = create_jwt_token(user.id)
    return AuthResponse(
        id=user.id, username=user.username, token=token, message="Signup sucessfull"
    )


@router.post("/login")
async def login(request: AuthRequest, db: Session = Depends(get_db)) -> AuthResponse:
    username = request.username
    password = request.password
    if username == "" or password == "":
        return AuthResponse(
            username="", message="Username and Password must not be empty"
        )
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return AuthResponse(username="", message="User not found")
    if verify_password(password=password, hashed_password=user.password):
        token = create_jwt_token(user.id)
        return AuthResponse(
            id=user.id, username=user.username, token=token, message="Login sucessfull"
        )
    return AuthResponse(message="Incorrect Password")
