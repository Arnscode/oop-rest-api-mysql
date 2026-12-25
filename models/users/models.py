from db_config import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, func # pyright: ignore[reportMissingImports]

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, autoincrement=True, unique=True)
    kode_user = Column(String(50), primary_key=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=False)
    role_id = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )