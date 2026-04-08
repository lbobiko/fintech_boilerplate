from pydantic import BaseModel, EmailStr, Field, ConfigDict
from enum import Enum


class UserCreate(BaseModel):
    email: EmailStr
    stripe_customer_id: str | None = None


class UserRead(BaseModel):
    id: int
    email: str
    stripe_customer_id: str | None = None

    model_config = ConfigDict(from_attributes=True)



class TransactionCreate(BaseModel):
    user_id: int
    amount: float = Field(gt=0)
    status: TransactionStatus


class TransactionRead(BaseModel):
    id: int
    user_id: int
    amount: float
    status: str

    model_config = ConfigDict(from_attributes=True)

class TransactionStatus(str, Enum):
    pending = "pending"
    success = "success"
    failed = "failed"