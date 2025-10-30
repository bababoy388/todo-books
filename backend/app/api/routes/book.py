import os
import uuid

from fastapi import APIRouter, UploadFile, File, Cookie
from fastapi.responses import FileResponse
from backend.app.models.book import Book
from backend.app.api.utils.helper import json_worker, get_user_data
from backend.app.api.utils.session import get_session
from backend.app.core.config import settings


router = APIRouter()

@router.get("/get-all-books")
def get_all_books(session_id: str = Cookie(None)):
    if session_id is None:
        return {"message": "No session id"}
    path = get_user_data(session_id, get_session())
    if path is None:
        return {"message": "Not Found"}
    return json_worker.get_data_from_json(path=path)

@router.get("/get-book/{id_book}")
def get_book(id_book: int, session_id: str = Cookie(None)):
    if session_id is None:
        return {"message": "No session id"}
    path = get_user_data(session_id, get_session())
    if path is None:
        return {"message": "Not Found"}
    data = json_worker.get_data_from_json(path=path)
    for book in data:
        if book['id'] == id_book:
            return book
    return {"message": "Book not found"}

@router.get("/get-photo/{id_book}")
def get_book_photo(id_book: int, session_id: str = Cookie(None)):
    if session_id is None:
        return {"message": "No session id"}
    path = get_user_data(session_id, get_session())
    data = json_worker.get_data_from_json(path=path)
    for book in data:
        if book['id'] == id_book:
            if book['photo'] is not None:
                image_path = os.path.join(settings.BASE_DIR / "data/photo", book['photo'])
                return FileResponse(image_path)
    return {"message": "Book not found"}

@router.post("/add-book")
def add_book(book: Book, session_id: str = Cookie(None)):
    if session_id is None:
        return {"message": "No session id"}
    path = get_user_data(session_id, get_session())
    data = json_worker.get_data_from_json(path=path)
    data.append(book.model_dump())
    json_worker.set_data_to_json(path=path, data=data)
    return {"message": "success"}

@router.post("/upload_photo/{id_book}")
async def upload_photo(id_book: int, file: UploadFile = File(...), session_id: str = Cookie(None)):
    if session_id is None:
        return {"message": "No session id"}
    path = get_user_data(session_id, get_session())
    data = json_worker.get_data_from_json(path=path)
    for item in data:
        if item['id'] == id_book:
            file_extension = os.path.splitext(file.filename)[1]
            unique_filename = f"{uuid.uuid4()}{file_extension}"
            file_path = os.path.join(settings.BASE_DIR / "data/photo", unique_filename)

            content = await file.read()
            with open(file_path, 'wb') as file:
                file.write(content)

            item['photo'] = unique_filename

            json_worker.set_data_to_json(path=path, data=data)

            return {"filename": unique_filename}

    return {"message": "Book not found"}

@router.put("/update-book/{id_book}")
def update_book(id_book: int, book: Book, session_id: str = Cookie(None)):
    if session_id is None:
        return {"message": "No session id"}
    path = get_user_data(session_id, get_session())
    data = json_worker.get_data_from_json(path=path)
    if data is None:
        return {"message": "Not Found"}
    for i, item in enumerate(data):
        if item['id'] == id_book:
            data[i] = book.model_dump()
            json_worker.set_data_to_json(path=path, data=data)
            return {"message": "success"}
    return {'message': 'Book not found'}

@router.delete("/delete-book/{id_book}")
def delete_book(id_book: int, session_id: str = Cookie(None)):
    if session_id is None:
        return {"message": "No session id"}
    path = get_user_data(session_id, get_session())
    data = json_worker.get_data_from_json(path=path)
    if data is None:
        return {"message": "Not Found"}
    for i, book in enumerate(data):
        if book['id'] == id_book:
            del data[i]
            json_worker.set_data_to_json(path=path, data=data)
            return {"message": "success"}
    return {"message": "Book not found"}