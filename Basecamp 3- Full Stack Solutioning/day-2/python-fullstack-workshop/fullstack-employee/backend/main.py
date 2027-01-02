from fastapi import FastAPI, HTTPException, Query, Response, status

from backend.schemas import EmployeeCreate, EmployeeOut
from backend.service import (
    create_employee,
    delete_employee,
    get_employee,
    get_all_employees,
    list_employees,
)

app = FastAPI(
    title="Full-Stack Employee API",
    description="FastAPI backend used by the Workshop Streamlit workshop",
    version="1.0.0",
)

@app.get("/")
def home():
    return {'message' : 'Welcome home'}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/employees", response_model=list[EmployeeOut])
def read_employees(
    search: str | None = Query(default=None, max_length=60),
):
    return list_employees(search)

@app.get("/get_all_employees", response_model= list[EmployeeOut])
def get_all_employes():
    return get_all_employees()
    # return list_employees()

@app.get("/employees/{employee_id}", response_model=EmployeeOut)
def read_employee(employee_id: int):
    employee = get_employee(employee_id)

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    return employee

@app.post(
    "/employees",
    response_model=EmployeeOut,
    status_code=status.HTTP_201_CREATED,
)
def add_employee(payload: EmployeeCreate):
    try:
        return create_employee(payload)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

@app.delete(
    "/employees/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_employee(employee_id: int):
    deleted = delete_employee(employee_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)