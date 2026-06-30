from sqlalchemy.orm import Session
from fastapi import HTTPException

from models.book import Book



def create_book(
    db: Session,
    book
):

    existing = db.query(Book).filter(
        Book.isbn == book.isbn
    ).first()


    if existing:
        raise HTTPException(
            status_code=400,
            detail="ISBN already exists"
        )


    new_book = Book(
        **book.model_dump()
    )


    db.add(new_book)
    db.commit()
    db.refresh(new_book)


    return new_book




def get_books(
    db: Session,
    search=None,
    category=None,
    page=1,
    limit=10
):

    query = db.query(Book).filter(
        Book.is_deleted == False
    )


    if search:

        query = query.filter(
            (Book.title.ilike(f"%{search}%")) |
            (Book.author.ilike(f"%{search}%"))
        )


    if category:

        query = query.filter(
            Book.category == category
        )


    return (
        query
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )




def get_book(
    db: Session,
    book_id: int
):

    book = db.query(Book).filter(
        Book.id == book_id,
        Book.is_deleted == False
    ).first()


    if not book:

        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )


    return book




def update_book(
    db: Session,
    book_id: int,
    book
):

    db_book = db.query(Book).filter(
        Book.id == book_id
    ).first()


    if not db_book:

        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )


    for key, value in book.model_dump().items():

        setattr(
            db_book,
            key,
            value
        )


    db.commit()
    db.refresh(db_book)


    return db_book




def delete_book(
    db: Session,
    book_id: int
):

    book = db.query(Book).filter(
        Book.id == book_id
    ).first()


    if not book:

        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )


    book.is_deleted = True


    db.commit()


    return {
        "message": "Book deleted successfully"
    }