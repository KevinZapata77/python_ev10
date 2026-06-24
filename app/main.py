from fastapi import FastAPI
from app.database.connection import engine, Base

# Importar modelos para que Alembic/create_all los detecte
from app.models import user_model, device_model, loan_model  # noqa: F401

from app.routes.user_routes import router as user_router
from app.routes.device_routes import router as device_router
from app.routes.loan_routes import router as loan_router
from app.routes.extra_routes import router as extra_router

# ─── Crear tablas al iniciar (desarrollo sin Alembic activo) ──────────────────
Base.metadata.create_all(bind=engine)

# ─── Metadatos OpenAPI ────────────────────────────────────────────────────────
tags_metadata = [
    {"name": "Users",   "description": "CRUD completo de usuarios."},
    {"name": "Devices", "description": "CRUD completo de dispositivos tecnológicos."},
    {"name": "Loans",   "description": "Gestión de préstamos: crear, listar, filtrar y devolver."},
]

app = FastAPI(
    title="device_systems API",
    description=(
        "API REST para la gestión de **usuarios**, **dispositivos** y **préstamos** "
        "del sistema device_systems.\n\n"
        "## Características\n"
        "- Modelos relacionados: User → Loan ← Device\n"
        "- Migraciones con Alembic\n"
        "- Consultas con joins y filtros avanzados\n"
        "- Pydantic v2 + SQLAlchemy\n"
        "## Roles permitidos\n"
        "`admin`, `user`, `support`\n"
        "## Tipos de dispositivo\n"
        "`laptop`, `tablet`, `proyector`, `camara`, `router`, `monitor`"
    ),
    version="4.0.0",
    contact={"name": "Kevin Andrés Zapata Murillo", "email": "kevin.zapata@sena.edu.co"},
    license_info={"name": "SENA – Ficha 3114227"},
    openapi_tags=tags_metadata,
)

# ─── Routers ─────────────────────────────────────────────────────────────────
app.include_router(user_router)
app.include_router(device_router)
app.include_router(loan_router)
app.include_router(extra_router)


@app.get("/", tags=["Root"], summary="Bienvenida")
def root():
    return {
        "message": "device_systems API v4.0.0",
        "descripcion": "Usuarios, Dispositivos y Préstamos con relaciones SQLAlchemy + Alembic",
        "docs": "/docs",
        "redoc": "/redoc",
    }
