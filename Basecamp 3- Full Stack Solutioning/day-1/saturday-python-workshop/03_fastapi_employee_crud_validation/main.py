from typing import Literal

from fastapi import FastAPI, HTTPException, Query, Response, status
from pydantic import BaseModel, Field, model_validator

app = FastAPI(title="Employee CRUD API", version="1.0.0")

Department = Literal["Engineering", "HR", "Finance", "Sales"]


class EmployeeWrite(BaseModel):
    """All required fields for creating or fully replacing an employee."""

    name: str = Field(min_length=2, max_length=60)
    department: Department
    salary: float = Field(gt=0, le=10_000_000)


class EmployeePatch(BaseModel):
    """Optional fields for a partial employee update."""

    name: str | None = Field(default=None, min_length=2, max_length=60)
    department: Department | None = None
    salary: float | None = Field(default=None, gt=0, le=10_000_000)

    @model_validator(mode="after")
    def reject_explicit_null_values(self):
        # A field may be omitted, but a supplied field cannot be null.
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"'{field_name}' cannot be null")
        return self

class EmployeeOut(EmployeeWrite):
    """Shape of an employee returned to the API client."""

    id: int


# In-memory sample data. It resets when the API process restarts.
employees: dict[int, dict] = {
    1: {
        "id": 1,
        "name": "Aanya",
        "department": "Engineering",
        "salary": 75000.0,
    },
    2: {
        "id": 2,
        "name": "Rohan",
        "department": "Finance",
        "salary": 65000.0,
    },
    3: {
        "id": 3,
        "name": "Anil",
        "department": "Engineering",
        "salary": 65000.0,
    },
}
next_employee_id = 4


@app.get("/")
def home():
    return {"message": "Employee CRUD API is running"}


@app.get("/employees", response_model=list[EmployeeOut])
def list_employees(search: str | None = Query(default=None, max_length=60)):
    #Why Query() taken?
    records = list(employees.values())

    if search:
        search_text = search.casefold() #?
        records = [
            item
            for item in records
            if search_text in item["name"].casefold()
            or search_text in item["department"].casefold()
        ]

    return records


@app.get("/employees/{employee_id}", response_model=EmployeeOut)
def get_employee(employee_id: int):
    employee = employees.get(employee_id)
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
def create_employee(payload: EmployeeWrite):
    global next_employee_id

    new_employee = {
        "id": next_employee_id,
        **payload.model_dump(),   #**payload.model_dump() ?
    }
    employees[next_employee_id] = new_employee
    next_employee_id += 1
    return new_employee


@app.put("/employees/{employee_id}", response_model=EmployeeOut)
def replace_employee(employee_id: int, payload: EmployeeWrite):
    if employee_id not in employees:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    # PUT replaces all editable employee fields with the supplied values.
    updated_employee = {
        "id": employee_id,
        **payload.model_dump(),
    }
    employees[employee_id] = updated_employee
    return updated_employee


@app.patch("/employees/{employee_id}", response_model=EmployeeOut)
def partially_update_employee(employee_id: int, payload: EmployeePatch):
    employee = employees.get(employee_id)
    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    updates = payload.model_dump(exclude_unset=True) 
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Provide at least one field to update",
        )

    # PATCH changes only the fields that the client supplied.
    employee.update(updates)
    return employee


@app.delete(
    "/employees/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_employee(employee_id: int):
    if employee_id not in employees:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    del employees[employee_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)

