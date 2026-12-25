from fastapi import APIRouter, Depends, HTTPException, status # pyright: ignore[reportMissingImports]
from sqlalchemy.orm import Session # pyright: ignore[reportMissingImports]`
from db_config import get_db
from models.users import models, crud
from schema import users as schemas

router = APIRouter(
    prefix="/users",
    tags=["Users"],
    responses={
        404: {"description": "User not found"}
    }
)


# READ: Menampilkan seluruh pengguna
@router.get("/", response_model=list[schemas.User])
def get_all_users(db: Session = Depends(get_db)):
    return crud.get_all_users(db=db)


# READ: Menampilkan detail pengguna berdasarkan kode_user
@router.get("/{kode_user}", response_model=schemas.User)
def get_user_detail(
    kode_user: str,
    db: Session = Depends(get_db)
):
    db_user = crud.get_user_by_kode(
        db=db,
        kode_user=kode_user
    )

    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return db_user


# CREATE: Menambahkan pengguna baru
@router.post(
    "/create-new",
    response_model=schemas.User,
    status_code=status.HTTP_201_CREATED
)
def create_new_user(
    user: schemas.CreateUser,
    db: Session = Depends(get_db)
):
    existing_user = crud.get_user_by_email_username(
        db=db,
        email=user.email,
        username=user.username
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email or username already exists"
        )

    return crud.create_new_user(
        db=db,
        user=user
    )


# UPDATE: Memperbarui data pengguna
@router.patch(
    "/{kode_user}",
    response_model=schemas.User
)
def update_existing_user(
    kode_user: str,
    user_update: schemas.UpdateUser,
    db: Session = Depends(get_db)
):
    db_user = crud.get_user_by_kode(
        db=db,
        kode_user=kode_user
    )

    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    update_data = user_update.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No valid fields provided for update"
        )

    return crud.update_user(
        db=db,
        db_user=db_user,
        user_update=user_update
    )


# DELETE: Menghapus pengguna
@router.delete("/{kode_user}")
def delete_existing_user(
    kode_user: str,
    db: Session = Depends(get_db)
):
    db_user = crud.get_user_by_kode(
        db=db,
        kode_user=kode_user
    )

    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    crud.delete_user(
        db=db,
        db_user=db_user
    )

    return {
        "status": "success",
        "message": f"User {kode_user} deleted"
    }


router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"message": "Not found"}}
)

@router.get("/", response_model=list[schemas.User])
def get_all_users(db: Session = Depends(get_db)):
    return db.query(models.Users).all()

@router.get("/{kode_user}", response_model=schemas.User)
def get_user_detail(kode_user: str, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_kode(db, kode_user=kode_user)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.post("/create-new", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def create_new_user(user: schemas.CreateUser, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email_username(db, email=user.email, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Email or username already exists")
    return crud.create_new_user(db=db, user=user)

@router.patch("/{kode_user}", response_model=schemas.User)
def update_existing_user(kode_user: str, user_update: schemas.UpdateUser, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_kode(db, kode_user=kode_user)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Memastikan payload update tidak kosong
    if not user_update.model_dump(exclude_unset=True):
        raise HTTPException(
            status_code=400, 
            detail="No valid fields provided for update (email and username cannot be modified)"
        )
        
    return crud.update_user(db=db, db_user=db_user, user_update=user_update)

@router.delete("/{kode_user}")
def delete_existing_user(kode_user: str, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_kode(db, kode_user=kode_user)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    crud.delete_user(db=db, db_user=db_user)
    return {"status": "success", "message": f"User {kode_user} deleted"}