from datetime import datetime, timezone
import secrets
from sqlalchemy import Boolean, DateTime, Integer, String, Text, false, true
from sqlalchemy.orm import Mapped, mapped_column
from order_api.db import Base


class order(Base):
    __tablename__ = "your_orders_maalik"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    order_name: Mapped[str] = mapped_column(String(120), nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    unique_id: Mapped[int] = mapped_column(
        Integer,
        unique=True, nullable=False,index=True, default = lambda:secrets.randbelow(9000)+1000
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    @property
    def total_price(self) -> int:
           return self.price * self.quantity



### CREATE TABLE tasks IF NOT EXISTS (
###     id INTEGER PRIMARY KEY AUTOINCREMENT,
###     title VARCHAR(120) NOT NULL,
###     description TEXT,
###     priority VARCHAR(16) NOT NULL DEFAULT 'medium',
###     done BOOLEAN NOT NULL DEFAULT 0,
###     created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
### );