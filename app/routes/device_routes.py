from fastapi import APIRouter, Depends, status, Response
from sqlalchemy.orm import Session
from typing import Optional
from app.dependencies.database_dependency import get_db
from app.schemas.device_schema import DeviceCreate, DeviceUpdate, DevicePatch, DeviceResponse
from app.services import device_service

router = APIRouter(prefix="/devices", tags=["Devices"])


@router.get("/", response_model=list[DeviceResponse], summary="Listar dispositivos")
def list_devices(
    device_type: Optional[str] = None,
    is_available: Optional[bool] = None,
    brand: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
):
    return device_service.get_all_devices(db, device_type, is_available, brand, search)


@router.get("/{device_id}", response_model=DeviceResponse, summary="Obtener dispositivo por ID")
def get_device(device_id: int, db: Session = Depends(get_db)):
    return device_service.get_device_by_id(db, device_id)


@router.post("/", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED, summary="Crear dispositivo")
def create_device(data: DeviceCreate, db: Session = Depends(get_db)):
    return device_service.create_device(db, data)


@router.put("/{device_id}", response_model=DeviceResponse, summary="Actualizar dispositivo completo")
def update_device(device_id: int, data: DeviceUpdate, db: Session = Depends(get_db)):
    return device_service.update_device(db, device_id, data)


@router.patch("/{device_id}", response_model=DeviceResponse, summary="Actualizar dispositivo parcial")
def patch_device(device_id: int, data: DevicePatch, db: Session = Depends(get_db)):
    return device_service.patch_device(db, device_id, data)


@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar dispositivo")
def delete_device(device_id: int, db: Session = Depends(get_db)):
    device_service.delete_device(db, device_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
