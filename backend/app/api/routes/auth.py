import json
import uuid

from fastapi import APIRouter, Response, Cookie
from backend.app.models.user import User
from backend.app.api.utils.helper import json_worker, hash_pw
from backend.app.api.utils.session import create_session, delete_session
from backend.app.core.config import settings


router = APIRouter()

@router.post("/register")
def register_user(user: User):
    data = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/user.json")
    for user_d in data:
        if user_d['username'] == user.username:
            return {"message": "Username already exists"}

    user_dict = user.model_dump()
    user_dict['password'] = hash_pw.hash_password(password=user.password)
    user_book = f"{uuid.uuid4()}"
    user_dict['book'] = user_book
    data.append(user_dict)
    json_worker.set_data_to_json(path=settings.BASE_DIR / "data/user.json", data=data)
    with open(settings.BASE_DIR / f"data/user_books/{user_book}.json", 'w', encoding='utf-8') as file:
        json.dump([], file, ensure_ascii=False, indent=4)

    return {"message": "success"}

@router.post("/login")
def login_user(user: User, response: Response, session_id: str = Cookie(None)):
    data = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/user.json")
    session = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/session.json")

    for i, used_session in enumerate(session):
        if used_session['token'] == session_id:
            json_worker.delete_data_to_json(path=settings.BASE_DIR / "data/session.json", id_data=i)
            break

    for user_d in data:
        if user_d['username'] == user.username and hash_pw.verify_password(plain_password=user.password, hashed_password=user_d['password']):
            token = create_session(user_d["username"])
            response.set_cookie(key="session_id", value=token)
            return {"message": "Login successful"}
    return {"message": "Login failed"}

@router.get("/logout")
def logout_user(response: Response, session_id: str = Cookie(None)):
    if not session_id:
        return {"message": "No session found"}

    data = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/session.json")
    for session in data:
        if session['token'] == session_id:
            delete_session(session_id)
            response.delete_cookie(key="session_id")
            return {"message": "Logout successful"}

    return {"message": "Session not found"}







