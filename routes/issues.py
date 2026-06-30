from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.issue import IssueCreate
from services.issue_service import issue_book, return_book

router = APIRouter(
    prefix="/issues",
    tags=["Issues"]
)


@router.post("/")
def create_issue(
    issue: IssueCreate,
    db: Session = Depends(get_db)
):
    return issue_book(
        db,
        issue.member_id,
        issue.book_id
    )


@router.put("/returns/{issue_id}")
def return_issue(
    issue_id: int,
    db: Session = Depends(get_db)
):
    return return_book(db, issue_id)