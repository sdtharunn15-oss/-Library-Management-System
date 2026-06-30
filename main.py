from fastapi import FastAPI
from fastapi.security import HTTPBearer

from database import Base, engine
import models

from routes.auth import router as auth_router
from routes.books import router as book_router
from routes.members import router as member_router
from routes.issues import router as issue_router


app = FastAPI(
    title="Library Management System"
)


security = HTTPBearer()


Base.metadata.create_all(bind=engine)


app.include_router(auth_router)
app.include_router(book_router)
app.include_router(member_router)
app.include_router(issue_router)



@app.get("/")
def home():
    return {
        "message": "Library API Running"
    }