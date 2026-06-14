from pydantic import BaseModel, EmailStr
from typing import Optional

class CustomerCreate(BaseModel):

    name: str

    email: EmailStr

    phone: str

    address: str


class CustomerUpdate(BaseModel):

    name: Optional[str] = None

    email: Optional[EmailStr] = None

    phone: Optional[str] = None

    address: Optional[str] = None


class CustomerOut(BaseModel):

    id: int

    name: str

    email: EmailStr

    phone: str

    address: str

    class Config:
        from_attributes = True