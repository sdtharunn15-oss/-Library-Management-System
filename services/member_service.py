from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.member import Member


def create_member(db: Session, member):
    existing = db.query(Member).filter(Member.email == member.email).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    db_member = Member(**member.model_dump())

    db.add(db_member)
    db.commit()
    db.refresh(db_member)

    return db_member


def get_members(db: Session):
    return db.query(Member).all()


def get_member(db: Session, member_id: int):
    member = db.query(Member).filter(Member.id == member_id).first()

    if not member:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    return member