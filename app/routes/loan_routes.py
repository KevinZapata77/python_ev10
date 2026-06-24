from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Optional
from app.dependencies.database_dependency import get_db
from app.schemas.loan_schema import LoanCreate, LoanResponse, LoanDetailResponse
from app.services import loan_service

router = APIRouter(prefix="/loans", tags=["Loans"])


@router.get("/", response_model=list[LoanDetailResponse], summary="Listar préstamos")
def list_loans(
    status: Optional[str] = None,
    user_email: Optional[str] = None,
    device_type: Optional[str] = None,
    db: Session = Depends(get_db),
):
    return loan_service.get_all_loans(db, status, user_email, device_type)


@router.get("/details", response_model=list[LoanDetailResponse], summary="Préstamos con detalle completo")
def loan_details(db: Session = Depends(get_db)):
    return loan_service.get_all_loans(db)


@router.get("/{loan_id}", response_model=LoanDetailResponse, summary="Obtener préstamo por ID")
def get_loan(loan_id: int, db: Session = Depends(get_db)):
    return loan_service.get_loan_by_id(db, loan_id)


@router.post("/", response_model=LoanDetailResponse, status_code=status.HTTP_201_CREATED, summary="Crear préstamo")
def create_loan(data: LoanCreate, db: Session = Depends(get_db)):
    return loan_service.create_loan(db, data)


@router.patch("/{loan_id}/return", response_model=LoanDetailResponse, summary="Devolver dispositivo")
def return_loan(loan_id: int, db: Session = Depends(get_db)):
    return loan_service.return_loan(db, loan_id)
