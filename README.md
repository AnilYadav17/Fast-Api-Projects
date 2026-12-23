# FastAPI Projects

A collection of hands-on Python backend projects built with **FastAPI**, **SQLAlchemy ORM**, **Pydantic**, **MySQL**, and **JWT Authentication**.

## Tech Stack
- **Framework:** FastAPI, Uvicorn
- **ORM & Database:** SQLAlchemy 2.0 (`DeclarativeBase`, `Mapped`, `mapped_column`), MySQL (`pymysql`)
- **Validation:** Pydantic v2 (`BaseModel`, `response_model`)
- **Auth:** JWT (`python-jose`), `HTTPBearer`, Role-Based Access Control (RBAC)
- **Architecture:** Routers (`APIRouter`), Services, DAOs, Custom Exception Handlers

## Projects Included

| Project | Focus |
| :--- | :--- |
| `Student_demo` | FastAPI fundamentals, path/query parameters, basic routes |
| `Student_app` | Pydantic schemas, MySQL integration, custom exceptions & handlers |
| `Student_app_1` | Modular `APIRouter` structure (`student`, `course`, `teacher`) |
| `Student_app_2` | Full CRUD endpoints with `response_model` and `HTTPException` |
| `HomeWork` | Multi-router `Product` and `User` API with MySQL |
| `Association` | SQLAlchemy relationships & associations |
| `EmployeeManagement` | Layered architecture (Routers → Services → DAOs → Models) |
| `One_to_Many_01` | One-to-Many (`Department` ↔ `Employee`) with cascade & exception handling |
| `day_11_layerd_one_to_one` | Layered One-to-One (`Person` ↔ `Profile`) |
| `day_11_dao_and_service_one_to_many` | Layered One-to-Many with DAO & Service layers |
| `day_11_layerd_many_to_many` | Layered Many-to-Many (`Employee` ↔ `Project`) with nested schemas |
| `Token_Demo_01` | JWT authentication & role-based access (`admin`, `hr`, `employee`) |

## Running Locally
```bash
uvicorn main:app --reload
```
