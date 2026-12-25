import uuid
from sqlalchemy import or_ # pyright: ignore[reportMissingImports]
from sqlalchemy.orm import Session # pyright: ignore[reportMissingImports]
from . import models
from .security import hash_password # pyright: ignore[reportMissingImports]
from schema import users as schemas

class UserCRUDService:
    """Class untuk mengelola operasi CRUD pengguna."""

    @staticmethod
    def get_user_by_kode(db: Session, kode_user: str):
        return (
            db.query(models.Users)
            .filter(models.Users.kode_user == kode_user)
            .first()
        )

    @staticmethod
    def get_user_by_email_username(
        db: Session,
        email: str,
        username: str
    ):
        return (
            db.query(models.Users)
            .filter(
                or_(
                    models.Users.email == email,
                    models.Users.username == username
                )
            )
            .first()
        )

    @staticmethod
    def get_all_users(db: Session):
        return db.query(models.Users).all()

    @staticmethod
    def create_new_user(db: Session, user: schemas.CreateUser):
        generated_kode = f"USR-{uuid.uuid4().hex[:8].upper()}"

        db_user = models.Users(
            kode_user=generated_kode,
            email=user.email,
            username=user.username,
            password_hash=hash_password(user.password),
            full_name=user.full_name,
            role_id=user.role_id
        )

        try:
            db.add(db_user)
            db.commit()
            db.refresh(db_user)
            return db_user
        except Exception:
            db.rollback()
            raise

    @staticmethod
    def update_user(
        db: Session,
        db_user: models.Users,
        user_update: schemas.UpdateUser
    ):
        update_data = user_update.model_dump(exclude_unset=True)

        # Field yang boleh diperbarui
        allowed_fields = {
            "password",
            "full_name",
            "role_id",
            "is_active"
        }

        for key in list(update_data.keys()):
            if key not in allowed_fields:
                update_data.pop(key)

        # Hash password sebelum disimpan
        if update_data.get("password"):
            update_data["password_hash"] = hash_password(
                update_data.pop("password")
            )
        else:
            update_data.pop("password", None)

        for key, value in update_data.items():
            setattr(db_user, key, value)

        try:
            db.commit()
            db.refresh(db_user)
            return db_user
        except Exception:
            db.rollback()
            raise

    @staticmethod
    def delete_user(db: Session, db_user: models.Users):
        try:
            db.delete(db_user)
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise


# Wrapper untuk menjaga kompatibilitas dengan router lama
get_user_by_kode = UserCRUDService.get_user_by_kode
get_user_by_email_username = UserCRUDService.get_user_by_email_username
get_all_users = UserCRUDService.get_all_users
create_new_user = UserCRUDService.create_new_user
update_user = UserCRUDService.update_user
delete_user = UserCRUDService.delete_user