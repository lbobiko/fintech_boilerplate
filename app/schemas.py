from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class TransactionStatus(str, Enum):
    pending = "pending"
    success = "success"
    failed = "failed"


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


class StripePaymentIntentRequest(BaseModel):
    amount: int = Field(gt=0)
    currency: str = "usd"


class StripePaymentIntentResponse(BaseModel):
    id: str | None = None
    status: str | None = None
    client_secret: str | None = None


class AiraloPackageResponse(BaseModel):
    data: Any | None = None