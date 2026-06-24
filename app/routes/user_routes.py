from fastapi import APIRouter, Depends, status, Response
from sqlalchemy.orm import Session
from typing import Optional
from app.dependencies.database_dependency import get_db
from app.schemas.user_schema import UserCreate, UserUpdate, UserPatch, UserResponse
from app.services import user_service

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserResponse], summary="Listar usuarios")
def list_users(
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
    order_by: str = "id",
    order_dir: str = "asc",
    db: Session = Depends(get_db),
):
    return user_service.get_all_users(db, role, is_active, order_by, order_dir)


@router.get("/{user_id}", response_model=UserResponse, summary="Obtener usuario por ID")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return user_service.get_user_by_id(db, user_id)


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Crear usuario")
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    return user_service.create_user(db, data)


@router.put("/{user_id}", response_model=UserResponse, summary="Actualizar usuario completo")
def update_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    return user_service.update_user(db, user_id, data)


@router.patch("/{user_id}", response_model=UserResponse, summary="Actualizar usuario parcial")
def patch_user(user_id: int, data: UserPatch, db: Session = Depends(get_db)):
    return user_service.patch_user(db, user_id, data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar usuario")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_service.delete_user(db, user_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
