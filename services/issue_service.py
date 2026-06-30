from sqlalchemy.orm import Session
from fastapi import HTTPException

from models.book import Book
from models.issue import Issue



def issue_book(
    db: Session,
    issue
):

    book = db.query(Book).filter(
        Book.id == issue.book_id,
        Book.is_deleted == False
    ).first()


    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )


    if book.available_copies <= 0:
        raise HTTPException(
            status_code=400,
            detail="Book unavailable"
        )


    existing = db.query(Issue).filter(
        Issue.book_id == issue.book_id,
        Issue.member_id == issue.member_id,
        Issue.is_returned == False
    ).first()


    if existing:
        raise HTTPException(
            status_code=400,
            detail="Book already issued to this member"
        )


    new_issue = Issue(
        member_id=issue.member_id,
        book_id=issue.book_id,
        is_returned=False
    )


    book.available_copies -= 1


    db.add(new_issue)
    db.commit()
    db.refresh(new_issue)


    return new_issue




def return_book(
    db: Session,
    issue_id: int
):

    issue = db.query(Issue).filter(
        Issue.id == issue_id
    ).first()


    if not issue:
        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )


    if issue.is_returned:
        raise HTTPException(
            status_code=400,
            detail="Book already returned"
        )


    book = db.query(Book).filter(
        Book.id == issue.book_id
    ).first()


    book.available_copies += 1


    issue.is_returned = True


    db.commit()
    db.refresh(issue)


    return issue




def get_member_books(
    db: Session,
    member_id: int
):

    books = (
        db.query(Book)
        .join(
            Issue,
            Book.id == Issue.book_id
        )
        .filter(
            Issue.member_id == member_id,
            Issue.is_returned == False
        )
        .all()
    )


    return books