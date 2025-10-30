from backend.app.api.utils.helper import json_worker
from backend.app.core.config import settings
import uuid


def create_session(user: str):
    token = uuid.uuid4().hex
    session = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/session.json")

    if session is None:
        session = []

    data = {"user": user, "token": token}
    session.append(data)
    json_worker.set_data_to_json(path=settings.BASE_DIR / "data/session.json", data=session)
    return token

def delete_session(session: str):
    data = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/session.json")
    found = False

    for i, data_session in enumerate(data):
        if data_session['token'] == session:
            del data[i]
            found = True
            break

    if found:
        json_worker.set_data_to_json(path=settings.BASE_DIR / "data/session.json", data=data)
        return {"message": "Logout successful"}

    return {"message": "session not found"}

def get_session():
    data = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/session.json")
    return data
