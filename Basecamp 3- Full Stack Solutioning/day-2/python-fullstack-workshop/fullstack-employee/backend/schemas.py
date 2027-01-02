from typing import Literal

from pydantic import BaseModel, Field

Department = Literal["Engineering", "HR", "Finance", "Sales", "AI"]

class EmployeeCreate(BaseModel):
    """Data a client must send to create an employee."""

    name: str = Field(min_length=2, max_length=60)
    department: Department
    salary: float = Field(gt=0, le=100000)

class EmployeeOut(EmployeeCreate):
    """Data returned to clients after an employee is created or read."""

    id: int