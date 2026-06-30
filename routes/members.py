from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.issue_service import get_member_books
from database import get_db
from schemas.member import MemberCreate, MemberResponse
from services.member_service import (
    create_member,
    get_members,
    get_member
)
from services.issue_service import get_member_books
from models.book import Book
router = APIRouter(
    prefix="/members",
    tags=["Members"]
)


@router.post("/", response_model=MemberResponse)
def add_member(
    member: MemberCreate,
    db: Session = Depends(get_db)
):
    return create_member(db, member)


@router.get("/", response_model=list[MemberResponse])
def read_members(db: Session = Depends(get_db)):
    return get_members(db)


@router.get("/{member_id}", response_model=MemberResponse)
def read_member(
    member_id: int,
    db: Session = Depends(get_db)
):
    return get_member(db, member_id)


@router.get("/{member_id}/books")
def member_books(
    member_id: int,
    db: Session = Depends(get_db)
):
    return get_member_books(db, member_id)

@router.get("/{member_id}/books")
def read_member_books(
    member_id: int,
    db: Session = Depends(get_db)
):

    return get_member_books(
        db,
        member_id
    )