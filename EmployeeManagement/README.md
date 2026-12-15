# Employee Management System (FastAPI + SQLAlchemy + MySQL)

## 1. Setup MySQL Database
Log into MySQL and create the database referenced in `database.py`:
```sql
CREATE DATABASE IF NOT EXISTS employee_db;
```
*(Update the username/password in `database.py` if your local MySQL credentials differ from `root:root`.)*

## 2. Install Dependencies
```bash
pip install -r requirements.txt
```

## 3. Run the Server
```bash
uvicorn main:app --port 8001 --reload
```
Open Swagger UI at: `http://127.0.0.1:8001/docs`

## 4. Sample API Test Payloads

### Step 1: Create Departments (`POST http://127.0.0.1:8001/departments/`)
```json
{
  "department_name": "IT",
  "location": "Indore"
}
```
```json
{
  "department_name": "HR",
  "location": "Bhopal"
}
```

### Step 2: Create Employee (`POST http://127.0.0.1:8001/employees/`)
```json
{
  "employee_name": "Anil Yadav",
  "salary": 50000,
  "department_id": 1
}
```
