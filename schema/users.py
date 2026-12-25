from pydantic import BaseModel, ConfigDict, EmailStr # pyright: ignore[reportMissingImports]

class UserBase(BaseModel):
    email: EmailStr
    username: str


class CreateUser(UserBase):
    password: str
    full_name: str
    role_id: int


class UpdateUser(BaseModel):
    # Email dan username tidak dapat diubah
    password: str | None = None
    full_name: str | None = None
    role_id: int | None = None
    is_active: bool | None = None


class User(UserBase):
    kode_user: str
    full_name: str
    role_id: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
