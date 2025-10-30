import uvicorn
from fastapi import FastAPI
from backend.app.api.routes import auth, book
from backend.app.core.config import settings


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    docs_url="/",
)

app.include_router(auth.router)
app.include_router(book.router)

if __name__ == "__main__":
    uvicorn.run(
        app,
        host = "127.0.0.1",
        port=8000,)