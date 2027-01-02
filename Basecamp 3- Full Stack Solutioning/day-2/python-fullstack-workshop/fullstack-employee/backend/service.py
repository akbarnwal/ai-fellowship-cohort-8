from backend.schemas import EmployeeCreate

# This dictionary simulates a data store for the workshop.
# A real application should use a persistent database.
_employees: dict[int, dict] = {}
_next_employee_id = 1

def reset_employees() -> None:
    """Restore predictable sample data for demos and automated tests."""
    global _employees, _next_employee_id

    _employees = {
        # 1: {
        #     "id": 1,
        #     "name": "Aanya",
        #     "department": "Engineering",
        #     "salary": 75000.0,
        # },
        # 2: {
        #     "id": 2,
        #     "name": "Rohan",
        #     "department": "Finance",
        #     "salary": 65000.0,
        # },
        # 3: {
        #     "id": 3,
        #     "name": "Anil",
        #     "department": "AI",
        #     "salary": 65000.0,
        # },
    }
    _next_employee_id = 4

def list_employees(search: str | None = None) -> list[dict]:
    """Return all employees, optionally filtered by name or department."""
    records = list(_employees.values())

    if search:
        search_text = search.casefold()
        records = [
            item
            for item in records
            if search_text in item["name"].casefold()
            or search_text in item["department"].casefold()
        ]

    # Return copies so callers do not directly modify the stored dictionaries.
    return [dict(item) for item in records] 

def get_all_employees() -> list[dict]: 
    records = list(_employees.values())
    # if len(_employees) == 0:
    #     return None
    # else:
    #     return [dict(item) for item in records]
        # return records
    return [dict(item) for item in records]    

def get_employee(employee_id: int) -> dict | None:
    """Return one employee, or None if the ID does not exist."""
    employee = _employees.get(employee_id)
    return dict(employee) if employee else None

def create_employee(payload: EmployeeCreate) -> dict:
    """Apply business rules and create an employee record."""
    global _next_employee_id

    normalized_name = payload.name.strip().casefold()

    # Business rule: same employee name cannot be repeated in the same department.
    duplicate_found = any(
        item["name"].strip().casefold() == normalized_name
        and item["department"] == payload.department
        for item in _employees.values()
    )

    if duplicate_found:
        raise ValueError("An employee with this name already exists in this department")

    new_employee = {
        "id": _next_employee_id,
        **payload.model_dump(),
        "name": payload.name.strip(),
    }

    _employees[_next_employee_id] = new_employee
    _next_employee_id += 1
    return dict(new_employee)

def delete_employee(employee_id: int) -> bool:
    """Delete an employee. Return False when the ID does not exist."""
    return _employees.pop(employee_id, None) is not None

# Load sample data when the backend module is imported.
reset_employees()