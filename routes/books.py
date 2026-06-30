from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.book import BookCreate, BookResponse
from auth.dependencies import get_current_user
from services.book_service import (
    create_book,
    get_books,
    get_book,
    update_book,
    delete_book
)


router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


# Create Book
@router.post("/", response_model=BookResponse)
def add_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):

    return create_book(
        db,
        book
    )



# Get Books
# Search + Filter + Pagination
@router.get("/")
def read_books(
    search: str = None,
    category: str = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return get_books(
        db,
        search=search,
        category=category,
        page=page,
        limit=limit
    )



# Get Single Book
@router.get("/{book_id}", response_model=BookResponse)
def read_book(
    book_id: int,
    db: Session = Depends(get_db)
):

    return get_book(
        db,
        book_id
    )



# Update Book
@router.put("/{book_id}", response_model=BookResponse)
def edit_book(
    book_id: int,
    book: BookCreate,
    db: Session = Depends(get_db)
):

    return update_book(
        db,
        book_id,
        book
    )



# Soft Delete Book
@router.delete("/{book_id}")
def remove_book(
    book_id: int,
    db: Session = Depends(get_db)
):

    return delete_book(
        db,
        book_id
    )