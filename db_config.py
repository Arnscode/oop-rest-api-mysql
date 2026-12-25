# from sqlalchemy import create_engine # pyright: ignore[reportMissingImports]
# from sqlalchemy.ext.declarative import declarative_base # pyright: ignore[reportMissingImports]
# from sqlalchemy.orm import sessionmaker # pyright: ignore[reportMissingImports]

# # SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root_supersecret_123@localhost:33061/auth_db"
# SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:@172.25.128.1:3306/auth_db"
# engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True)
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base = declarative_base() # pyright: ignore[reportUndefinedVariable]

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db 
#     finally:
#         db.close()

import os

from sqlalchemy import create_engine # pyright: ignore[reportMissingImports]
from sqlalchemy.ext.declarative import declarative_base # pyright: ignore[reportMissingImports]
from sqlalchemy.orm import sessionmaker # pyright: ignore[reportMissingImports]

# Konfigurasi database MySQL XAMPP
DB_HOST = os.getenv("DB_HOST", "172.25.128.1")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_USER = os.getenv("DB_USER", "api_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "ApiUasPbo_2026!")
DB_NAME = os.getenv("DB_NAME", "auth_db")

# URL koneksi SQLAlchemy
SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
)

# Membuat engine database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)

# Membuat session database
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base untuk model ORM
Base = declarative_base()


# Dependency untuk mendapatkan koneksi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()