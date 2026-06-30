from pydantic import BaseModel, EmailStr, Field


class MemberBase(BaseModel):

    name: str

    email: EmailStr

    phone: str = Field(
        pattern=r"^[6-9]\d{9}$"
    )

    is_active: bool = True



class MemberCreate(MemberBase):
    pass



class MemberResponse(MemberBase):

    id: int

    class Config:
        from_attributes = True