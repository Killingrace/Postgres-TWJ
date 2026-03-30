from app.core.database import BaseORM
from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped


class UserORM(BaseORM):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    password: Mapped[str] = mapped_column(String(256), nullable=False)