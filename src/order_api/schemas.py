from datetime import datetime
from pydantic import (
    BaseModel, ConfigDict, Field,
     field_validator,
)



class orderBase(BaseModel):
    order_name: str = Field(..., min_length=1, max_length=120)
    price: int = Field(..., ge=1, le=100000)
    quantity: int = Field(default=1, ge=1, le=1000)

    @field_validator("order_name")
    @classmethod
    def normalize_order_name(cls, v: str) -> str:
        cleaned = " ".join(v.split())
        if not cleaned:
            raise ValueError("Order name cannot be blank")
        return cleaned


class orderCreate(orderBase):
    pass


class orderPatch(BaseModel):
    order_name: str | None = Field(default=None, min_length=1, max_length=120)
    price: int | None = Field(default=None, ge=1, le=100000)
    quantity: int | None = Field(default=None, ge=1, le=1000)


class orderRead(orderBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unique_id: int
    order_name: str
    total_price: int
    created_at: datetime

