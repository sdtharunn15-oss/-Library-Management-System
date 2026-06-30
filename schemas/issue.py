from pydantic import BaseModel
from datetime import datetime


class IssueCreate(BaseModel):
    member_id: int
    book_id: int


class IssueResponse(BaseModel):
    id: int
    member_id: int
    book_id: int
    issue_date: datetime
    is_returned: bool

    class Config:
        from_attributes = True