# EV10 – FastAPI Avanzado: Migraciones con Alembic, Asociaciones de Modelos y Consultas con Joins

**GA1-220501096-01-AA1-EV10**  
**Aprendiz:** Kevin Andrés Zapata Murillo | **Ficha:** 3114227 | **Instructor:** Carlos Navia
**Programa:** Tecnología en Análisis y Desarrollo de Software – SENA  

---

## Descripción

Esta actividad evoluciona la API **device_systems** (EV09), que ya tenía persistencia de usuarios con SQLAlchemy, incorporando tres capacidades nuevas:

1. **Migraciones de base de datos con Alembic** – versionamiento controlado del esquema.
2. **Asociaciones entre modelos** – relaciones One-to-Many entre `User`, `Device` y `Loan`.
3. **Consultas avanzadas con joins y filtros** – endpoints que combinan datos de varias tablas.

---

## Tecnologías

| Herramienta | Uso |
|---|---|
| FastAPI | Framework web REST |
| SQLAlchemy | ORM y definición de modelos |
| Alembic | Migraciones de base de datos |
| Pydantic v2 | Validación de datos y schemas |
| SQLite | Base de datos de desarrollo |
| Uvicorn | Servidor ASGI |

---

## Estructura del proyecto

```
device_systems/
├── app/
│   ├── main.py
│   ├── database/
│   │   └── connection.py          # engine, SessionLocal, Base
│   ├── models/
│   │   ├── user_model.py          # Tabla users
│   │   ├── device_model.py        # Tabla devices
│   │   └── loan_model.py          # Tabla loans (FK a users y devices)
│   ├── schemas/
│   │   ├── user_schema.py
│   │   ├── device_schema.py
│   │   └── loan_schema.py         # Incluye LoanDetailResponse con datos relacionados
│   ├── routes/
│   │   ├── user_routes.py
│   │   ├── device_routes.py
│   │   ├── loan_routes.py
│   │   └── extra_routes.py        # /users/{id}/loans y /devices/{id}/loans
│   ├── services/
│   │   ├── user_service.py
│   │   ├── device_service.py
│   │   └── loan_service.py        # Lógica de negocio + joins
│   └── dependencies/
│       └── database_dependency.py # Depends(get_db)
├── alembic/
│   ├── versions/                  # Archivos de migración generados
│   ├── env.py                     # Configuración Alembic + modelos
│   └── script.py.mako
├── alembic.ini
├── requirements.txt
└── README.md
```

---

## Instalación y ejecución

```bash
# 1. Clonar el repositorio
git clone https://github.com/KevinZapata77/python_ev10
cd device_systems

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Aplicar migraciones con Alembic
alembic upgrade head

# 5. Iniciar el servidor
uvicorn app.main:app --reload
```

La API queda disponible en `http://127.0.0.1:8000`  
Swagger UI → `http://127.0.0.1:8000/docs`  
ReDoc → `http://127.0.0.1:8000/redoc`

---

## Migraciones con Alembic

Alembic permite versionar los cambios del esquema de base de datos de forma controlada, sin borrar datos existentes.

### Comandos usados

```bash
# Inicializar Alembic (solo la primera vez)
alembic init alembic

# Generar migración automática detectando cambios en los modelos
alembic revision --autogenerate -m "create devices and loans tables"

# Aplicar la migración a la base de datos
alembic upgrade head

# Ver historial de migraciones
alembic history

# Revertir la última migración
alembic downgrade -1
```

> **Nota:** el archivo `alembic/env.py` importa `Base` y todos los modelos para que la detección automática funcione correctamente.

---

## Modelos y relaciones

### Diagrama simplificado

```
users (1) ──< loans (N) >── devices (1)
```

Un usuario puede tener muchos préstamos.  
Un dispositivo puede aparecer en muchos préstamos históricos.  
Cada préstamo pertenece a exactamente un usuario y un dispositivo.

### Campos principales

**users**

| Campo | Tipo | Restricción |
|---|---|---|
| id | Integer | PK, autoincrement |
| name | String(100) | NOT NULL |
| email | String(255) | UNIQUE, NOT NULL |
| role | String(50) | NOT NULL |
| is_active | Boolean | default True |
| created_at | DateTime | default utcnow |

**devices**

| Campo | Tipo | Restricción |
|---|---|---|
| id | Integer | PK |
| name | String(150) | NOT NULL |
| serial_number | String(100) | UNIQUE, NOT NULL |
| device_type | String(50) | NOT NULL |
| brand | String(100) | nullable |
| is_available | Boolean | default True |
| created_at | DateTime | default utcnow |

**loans**

| Campo | Tipo | Restricción |
|---|---|---|
| id | Integer | PK |
| user_id | Integer | FK → users.id |
| device_id | Integer | FK → devices.id |
| loan_date | DateTime | default utcnow |
| return_date | DateTime | nullable |
| status | String(20) | active / returned / overdue |

### Relaciones en SQLAlchemy

```python
# En User
loans = relationship("Loan", back_populates="user")

# En Device
loans = relationship("Loan", back_populates="device")

# En Loan
user   = relationship("User",   back_populates="loans")
device = relationship("Device", back_populates="loans")
```

---

## Endpoints

### Users

| Método | Ruta | Descripción | Código |
|---|---|---|---|
| GET | `/users/` | Listar usuarios (filtros: role, is_active, order_by) | 200 |
| GET | `/users/{id}` | Obtener usuario por ID | 200 / 404 |
| POST | `/users/` | Crear usuario | 201 / 400 |
| PUT | `/users/{id}` | Actualizar completo | 200 / 404 |
| PATCH | `/users/{id}` | Actualizar parcial | 200 / 400 / 404 |
| DELETE | `/users/{id}` | Eliminar usuario | 204 / 404 |

### Devices

| Método | Ruta | Descripción | Código |
|---|---|---|---|
| GET | `/devices/` | Listar dispositivos (filtros: device_type, is_available, brand, search) | 200 |
| GET | `/devices/{id}` | Obtener dispositivo por ID | 200 / 404 |
| POST | `/devices/` | Crear dispositivo | 201 / 400 |
| PUT | `/devices/{id}` | Actualizar completo | 200 / 404 |
| PATCH | `/devices/{id}` | Actualizar parcial | 200 / 400 / 404 |
| DELETE | `/devices/{id}` | Eliminar dispositivo | 204 / 404 |

### Loans

| Método | Ruta | Descripción | Código |
|---|---|---|---|
| GET | `/loans/` | Listar préstamos (filtros: status, user_email, device_type) | 200 |
| GET | `/loans/details` | Todos los préstamos con detalle completo | 200 |
| GET | `/loans/{id}` | Obtener préstamo por ID | 200 / 404 |
| POST | `/loans/` | Crear préstamo | 201 / 404 / 409 |
| PATCH | `/loans/{id}/return` | Devolver dispositivo | 200 / 404 / 409 |
| GET | `/users/{id}/loans` | Préstamos de un usuario | 200 / 404 |
| GET | `/devices/{id}/loans` | Historial de préstamos de un dispositivo | 200 / 404 |

---

## Ejemplos de peticiones

### Crear dispositivo

```http
POST /devices/
Content-Type: application/json

{
  "name": "Laptop Lenovo ThinkPad",
  "serial_number": "LEN-2024-001",
  "device_type": "laptop",
  "brand": "Lenovo"
}
```

### Crear préstamo

```http
POST /loans/
Content-Type: application/json

{
  "user_id": 1,
  "device_id": 1
}
```

### Respuesta detallada (LoanDetailResponse)

```json
{
  "id": 1,
  "status": "active",
  "loan_date": "2026-06-11T12:00:00",
  "return_date": null,
  "user": {
    "id": 1,
    "name": "Ana Pérez",
    "email": "ana@sena.edu.co"
  },
  "device": {
    "id": 1,
    "name": "Laptop Lenovo ThinkPad",
    "serial_number": "LEN-2024-001",
    "device_type": "laptop"
  }
}
```

### Devolver dispositivo

```http
PATCH /loans/1/return
```

### Filtros avanzados

```http
GET /loans/?status=active
GET /loans/?device_type=laptop
GET /loans/?user_email=ana@sena.edu.co
GET /devices/?is_available=true&device_type=laptop
GET /devices/?search=thinkpad
```

---

## Códigos de estado HTTP

| Caso | Código |
|---|---|
| Creación exitosa | 201 Created |
| Consulta / actualización exitosa | 200 OK |
| Eliminación exitosa | 204 No Content |
| Recurso no encontrado | 404 Not Found |
| Dato duplicado (email, serial) | 400 Bad Request |
| Regla de negocio incumplida (dispositivo no disponible, préstamo ya devuelto) | 409 Conflict |
| Error de validación Pydantic | 422 Unprocessable Entity |

---

## Diferencia entre modelo SQLAlchemy y schema Pydantic

| Concepto | SQLAlchemy (modelo) | Pydantic (schema) |
|---|---|---|
| **Propósito** | Representa la tabla en la base de datos | Valida y serializa datos de entrada/salida de la API |
| **Hereda de** | `Base` (declarative) | `BaseModel` |
| **Interactúa con** | La BD (INSERT, SELECT, etc.) | El cliente HTTP (JSON) |
| **Ejemplo** | `user_model.py → class User(Base)` | `user_schema.py → class UserCreate(BaseModel)` |

---

## Rama de trabajo

```bash
git checkout -b device_systems_alembic_relaciones
# ... commits con el desarrollo ...
git checkout main
git merge device_systems_alembic_relaciones
```

---

## Reflexión final

Esta actividad fue clave para entender cómo escalar una API de una sola tabla a un sistema relacional real. Lo más valioso fue comprender que Alembic no solo crea tablas, sino que permite evolucionar el esquema sin perder datos, algo esencial en proyectos en producción. Las relaciones entre modelos con `relationship()` y `back_populates` hacen que SQLAlchemy maneje automáticamente la navegación entre objetos relacionados, y los joins con `joinedload` permiten traer toda la información necesaria en una sola consulta eficiente, evitando el problema N+1.
