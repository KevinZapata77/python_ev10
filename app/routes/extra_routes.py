from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies.database_dependency import get_db
from app.schemas.loan_schema import LoanDetailResponse
from app.services import loan_service

router = APIRouter(tags=["Loans"])


@router.get("/users/{user_id}/loans", response_model=list[LoanDetailResponse], summary="Préstamos de un usuario")
def loans_by_user(user_id: int, db: Session = Depends(get_db)):
    return loan_service.get_loans_by_user(db, user_id)


@router.get("/devices/{device_id}/loans", response_model=list[LoanDetailResponse], summary="Historial de préstamos de un dispositivo")
def loans_by_device(device_id: int, db: Session = Depends(get_db)):
    return loan_service.get_loans_by_device(db, device_id)
