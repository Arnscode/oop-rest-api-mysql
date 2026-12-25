
from fastapi import FastAPI
from db_config import engine, Base
from routers import users

# Membuat tabel jika belum tersedia
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Management REST API",
    description="REST API untuk manajemen pengguna dan hak akses",
    version="1.0.0"
)

# Mengaktifkan router pengguna
app.include_router(users.router)


@app.get("/")
def read_root():
    return {
        "message": "User Management REST API",
        "status": "running"
    }