# Full-Stack Python Workshop: Frontend/Backend Wiring, Business Logic, and Testing

> **Training date:** Sunday, 20 December 2026  
> **Prepared / updated:** Saturday, 19 December 2026  

> **Audience:** Participants who attended Saturday or have equivalent beginner-to-intermediate Python knowledge
> **Suggested duration:** Full-day workshop
> **Operating systems covered:** Windows 10/11, Ubuntu/Linux, and macOS
> **Main outcome:** First consume a public fake REST API from Streamlit and display users/products in tables; then build and test a full-stack employee application using Streamlit as the frontend and FastAPI as the backend.

---

## 1. Learning objectives

By the end of the session, participants should be able to:

1. Explain how a frontend communicates with a backend API.
2. Build a Streamlit application that consumes fake REST API endpoints for users and products and displays the results in tables.
3. Separate UI code, API communication, request/response schemas, and business logic.
4. Build a small FastAPI backend with a service layer.
5. Connect a Streamlit frontend to FastAPI using HTTP requests.
6. Handle loading, success, validation, API, and network errors.
7. Test API behavior with `pytest` and FastAPI `TestClient`.
8. Perform a manual end-to-end test through the actual browser interface.
9. Identify what must change before replacing in-memory data with a real database or deploying the application.

## 1.1 Complete workshop folder structure

Create **one main folder** for the entire workshop. Both projects will be inside this folder. Participants should not create separate top-level folders for each exercise.

```text
python-fullstack-workshop/
|
|-- requirements.txt
|-- .venv/
|
|-- fake-api-streamlit/
|   |-- api_client.py
|   |-- streamlit_app.py
|
|-- fullstack-employee/
|   |-- basic_math.py
|   |
|   |-- backend/
|   |   |-- __init__.py
|   |   |-- main.py
|   |   |-- schemas.py
|   |   |-- service.py
|   |
|   |-- frontend/
|   |   |-- api_client.py
|   |   |-- streamlit_app.py
|   |
|   |-- tests/
|       |-- test_basic_math.py
|       |-- test_api.py
```

**What each folder is for**

- `python-fullstack-workshop/`: Main workspace for the complete workshop.
- `.venv/`: One Python virtual environment shared by both workshop projects.
- `requirements.txt`: Installs all packages needed for both projects.
- `fake-api-streamlit/`: First exercise; Streamlit consumes an existing public fake API.
- `fullstack-employee/`: Second exercise; participants build their own FastAPI backend and connect a Streamlit frontend.
- `backend/`: FastAPI routes, Pydantic schemas, and business logic.
- `frontend/`: Streamlit UI and the HTTPX API client.
- `tests/`: Simple Python function tests first, followed by FastAPI API tests.

**Important:** Create the folder structure once at the beginning. During the workshop, create the files inside the folders shown above. Do not create another `sunday-*` project folder.

### 1.2 Create the workspace and install dependencies

Run these commands once from the location where you keep your training projects.

**Windows PowerShell**

```powershell
mkdir python-fullstack-workshop
cd python-fullstack-workshop
mkdir fake-api-streamlit, fullstack-employee
mkdir fullstack-employee\backend, fullstack-employee\frontend, fullstack-employee\tests
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```bat
mkdir python-fullstack-workshop
cd python-fullstack-workshop
mkdir fake-api-streamlit
mkdir fullstack-employee
mkdir fullstack-employee\backend
mkdir fullstack-employee\frontend
mkdir fullstack-employee\tests
py -3.14 -m venv .venv
.venv\Scripts\activate.bat
```

**Ubuntu/Linux/macOS**

```bash
mkdir -p python-fullstack-workshop/fake-api-streamlit
mkdir -p python-fullstack-workshop/fullstack-employee/backend
mkdir -p python-fullstack-workshop/fullstack-employee/frontend
mkdir -p python-fullstack-workshop/fullstack-employee/tests
cd python-fullstack-workshop
python3.14 -m venv .venv
source .venv/bin/activate
```

Create the root-level `requirements.txt`:

```text
fastapi
uvicorn
pydantic
streamlit
requests==2.32.4
httpx
pytest
```

Install everything once:

```bash
python -m pip install --upgrade pip
python -m pip install --only-binary=:all: -r requirements.txt
python --version
```

Expected Python version begins with `Python 3.14`. Keep the virtual environment activated while working on either project. Open new terminals at the `python-fullstack-workshop` root and activate the same `.venv` before running commands.

---

## 2. Prerequisites

**Python version for this workshop:** Use regular 64-bit CPython 3.14 (not the free-threaded `3.14t` build). Official installer: <https://www.python.org/downloads/windows/>. On Windows, `py -0p` lists installed Python runtimes; use `py -3.14` to select Python 3.14. On Ubuntu/Linux/macOS, use `python3.14` if that command is installed.

Participants should ideally be familiar with:

- Python variables, functions, lists, dictionaries, imports, and virtual environments.
- FastAPI routes, GET/POST methods, JSON, Pydantic validation, and Swagger UI.
- Streamlit text inputs, select boxes, forms, buttons, and tables.
- Running a backend and a frontend in separate terminals.

### 2.1 Check the environment

**Windows PowerShell**

```powershell
py -3.14 --version
```

**Linux/macOS Terminal**

```bash
python3.14 --version
```

**Recommended approach:** Continue in the same project folder used on Saturday. This reuses the existing `.venv` and installed packages. Create the `backend`, `frontend`, and `tests` folders inside that project root; the Saturday files can remain there and do not affect Workshop's application.

If you prefer a clean Workshop project folder, create a new virtual environment in that folder and install the requirements as shown in Section 2.2. Do not try to use a virtual environment from a different folder unless you activate it by its actual path.

### 2.2 Activate the workshop virtual environment

The workshop uses the single `.venv` created in Section 1.2.

**Windows PowerShell** — run from `python-fullstack-workshop`:

```powershell
.\\.venv\\Scripts\\Activate.ps1
```

**Windows Command Prompt** — run from `python-fullstack-workshop`:

```bat
.venv\\Scripts\\activate.bat
```

**Linux/macOS** — run from `python-fullstack-workshop`:

```bash
source .venv/bin/activate
```

If PowerShell blocks activation, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\\.venv\\Scripts\\Activate.ps1
```

Check the active interpreter:

```bash
python --version
python -m pip --version
```

Do not create a second `.venv` inside `fake-api-streamlit` or `fullstack-employee`. Both projects use the root-level environment and `requirements.txt`.

## 3. Understand frontend/backend communication

### 3.1 Frontend definition

The **frontend** is the part of an application that users see and interact with. In this workshop, Streamlit displays forms, search fields, buttons, messages, and employee data.

### 3.2 Backend definition

The **backend** receives requests, validates data, applies business rules, reads or writes data, and returns responses. In this workshop, FastAPI provides the backend endpoints.

### 3.3 API client definition

An **API client** is code that sends HTTP requests to another application or service. We will create a small Python module that uses `httpx` to call FastAPI.

### 3.4 Business logic definition

**Business logic** represents the rules that make an application behave correctly for its business purpose. Examples include preventing duplicate employees, limiting access to an operation, calculating a total, and checking an order's eligibility.

Business rules should not be scattered throughout UI code. The backend should enforce important rules because different clients may call the same API.

### 3.5 Full-stack request flow

```text
User in Browser
      |
      v
Streamlit Frontend
      |
      v
API Client (HTTPX)
      |
      | HTTP request with JSON
      v
FastAPI Route / Controller
      |
      v
Pydantic Schema Validation
      |
      v
Business Service Layer
      |
      v
Temporary Data Store (in-memory for this workshop)
      |
      v
FastAPI JSON Response
      |
      v
API Client -> Streamlit UI -> User
```

**Important:** Streamlit's Python server sends the HTTP request to FastAPI. The browser does not call FastAPI directly in this design. Therefore, a browser CORS configuration is normally not needed for this local Streamlit-to-FastAPI example. A browser-based JavaScript frontend that calls the API directly is a different architecture and may require CORS configuration.

### 3.6 Preparation project: Streamlit consumes a fake REST API

Before connecting Streamlit to the FastAPI application that we build ourselves, start with an existing REST API. This makes the frontend-to-API communication easy to understand because we do not need to write a backend yet.

**Learning goal:** Create a separate project directory named `fake-api-streamlit`. Streamlit will call two GET endpoints from the DummyJSON fake REST API:

- Users: `https://dummyjson.com/users?limit=30`
- Products: `https://dummyjson.com/products?limit=30`

The application will display the user list and product list in separate tables. This is a read-only demonstration; it does not create or update real users or products.

#### 3.6.1 Understand the flow

```text
User opens Streamlit in browser
            |
            v
Streamlit application (Python)
            |
            v
API client (Requests library)
            |
            | GET /users?limit=30
            | GET /products?limit=30
            v
DummyJSON fake REST API (external service)
            |
            | JSON response
            v
API client extracts users[] / products[]
            |
            v
Streamlit displays two data tables
```

**Important distinction:** In this first project, DummyJSON is the backend/API provider. Streamlit is only the frontend client. In the next project, participants will create their own backend using FastAPI and connect Streamlit to that local backend.

#### 3.6.2 Open the project folder

The `fake-api-streamlit` folder was already created in the complete structure at the beginning of these notes. It is inside `python-fullstack-workshop`.

Do not create another project root or another virtual environment.

#### 3.6.3 Use the common requirements file

The root-level `requirements.txt` already contains Streamlit and Requests, along with the packages needed for the second project.

If the packages are not installed yet, run this command from `python-fullstack-workshop` with the root `.venv` activated:

```bash
python -m pip install --only-binary=:all: -r requirements.txt
```

#### 3.6.4 Create the project files

Create these two files inside `fake-api-streamlit`:

```text
python-fullstack-workshop/
|-- requirements.txt
|-- .venv/
|-- fake-api-streamlit/
    |-- api_client.py
    |-- streamlit_app.py
```

- `api_client.py`: Makes HTTP GET requests and extracts the data arrays from JSON responses.
- `streamlit_app.py`: Displays page headings, metrics, refresh button, and tables.
- `requirements.txt`: The shared dependency file is in the main `python-fullstack-workshop` folder.

#### 3.6.5 Implement the API client

Create `api_client.py`:

```python
import requests

BASE_URL = "https://dummyjson.com"
TIMEOUT_SECONDS = 10


def get_users(limit: int = 30) -> list[dict]:
    """Fetch users from the DummyJSON fake REST API."""
    response = requests.get(
        f"{BASE_URL}/users",
        params={"limit": limit},
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    payload = response.json()
    return payload.get("users", [])


def get_products(limit: int = 30) -> list[dict]:
    """Fetch products from the DummyJSON fake REST API."""
    response = requests.get(
        f"{BASE_URL}/products",
        params={"limit": limit},
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    payload = response.json()
    return payload.get("products", [])
```

**Trainer explanation:**

- `requests.get()` sends an HTTP GET request.
- `params={"limit": limit}` creates a query string such as `?limit=30`.
- `timeout=10` prevents the application from waiting indefinitely.
- `raise_for_status()` raises an exception for HTTP error responses (4xx/5xx).
- `response.json()` converts the JSON response into Python dictionaries/lists.
- The API response is an object containing a `users` or `products` array, so we extract that array with `.get()`.

#### 3.6.6 Build the Streamlit UI

Create `streamlit_app.py`:

```python
import requests
import streamlit as st

from api_client import get_products, get_users

st.set_page_config(page_title="Fake REST API Explorer", layout="wide")
st.title("Fake REST API Explorer")
st.write("Consume users and products from an existing REST API.")
st.caption("Data source: DummyJSON | HTTP method: GET")

limit = st.selectbox("Number of records to load", [10, 20, 30, 50], index=2)

if st.button("Refresh data"):
    st.rerun()

try:
    with st.spinner("Calling the fake REST API..."):
        users = get_users(limit)
        products = get_products(limit)

    st.success("Data loaded successfully.")

    user_tab, product_tab = st.tabs(["Users", "Products"])

    with user_tab:
        st.subheader("User list")
        st.metric("Users returned", len(users))

        user_rows = [
            {
                "ID": user.get("id"),
                "First Name": user.get("firstName"),
                "Last Name": user.get("lastName"),
                "Email": user.get("email"),
                "Age": user.get("age"),
                "Gender": user.get("gender"),
                "Company": user.get("company", {}).get("name"),
                "City": user.get("address", {}).get("city"),
            }
            for user in users
        ]
        st.dataframe(user_rows, use_container_width=True, hide_index=True)

    with product_tab:
        st.subheader("Product list")
        st.metric("Products returned", len(products))

        product_rows = [
            {
                "ID": product.get("id"),
                "Title": product.get("title"),
                "Category": product.get("category"),
                "Price": product.get("price"),
                "Rating": product.get("rating"),
                "Stock": product.get("stock"),
                "Brand": product.get("brand"),
            }
            for product in products
        ]
        st.dataframe(product_rows, use_container_width=True, hide_index=True)

except requests.RequestException as exc:
    st.error("Could not contact the fake REST API.")
    st.code(str(exc))
    st.info("Check your internet connection and try refreshing the page.")
except (KeyError, TypeError, ValueError) as exc:
    st.error("The API response was not in the expected format.")
    st.code(str(exc))
```

#### 3.6.7 Run the application

Activate the root `.venv`, then change directory to `fake-api-streamlit` before running the command.

```bash
cd fake-api-streamlit
python -m streamlit run streamlit_app.py
```

Streamlit normally opens the browser automatically. If it does not, open the local URL printed in the terminal, usually `http://localhost:8501`.

**Expected result:**

- The page title is **Fake REST API Explorer**.
- The Users tab shows a table with ID, first name, last name, email, age, gender, company, and city.
- The Products tab shows a table with ID, title, category, price, rating, stock, and brand.
- Changing the record limit and refreshing loads a different number of records.

#### 3.6.8 Test the API endpoints independently

Open these URLs in a browser to inspect the raw JSON responses:

- <https://dummyjson.com/users?limit=5>
- <https://dummyjson.com/products?limit=5>

Ask participants to identify the outer JSON object and the `users` / `products` arrays. Compare the raw JSON with the columns shown in Streamlit.

#### 3.6.9 Common errors

| Problem | Likely reason | What to check |
|---|---|---|
| `ModuleNotFoundError: No module named 'streamlit'` | Dependencies installed outside the active environment | Activate this project's `.venv`, then install `requirements.txt` |
| `ModuleNotFoundError: No module named 'requests'` | Requests is not installed in this environment | Run `python -m pip install --only-binary=:all: -r requirements.txt` |
| Connection timeout / DNS error | Internet or external API unavailable | Check internet access and open the endpoint URL in a browser |
| Table is empty | API response shape or endpoint changed | Inspect `response.json()` and confirm the expected array key |
| Wrong Python version | Virtual environment created with another interpreter | Recreate `.venv` using `py -3.14` or `python3.14` |

#### 3.6.10 Trainer discussion and mini-exercises

1. Which line sends the HTTP request?
2. What is the difference between an endpoint URL and a query parameter?
3. Why do we call `response.raise_for_status()`?
4. Why does the API client return a list rather than the complete response dictionary?
5. Add a `Company` or `Department` column to the users table using a field from the JSON response.
6. Add a `Minimum price` filter to the products table using Streamlit widgets.
7. Change the API limit and observe how the number of displayed rows changes.

**Checkpoint before moving to FastAPI:** Participants should be able to explain that Streamlit is the client, Requests sends the GET calls, DummyJSON is the external API, JSON is the response format, and `st.dataframe()` displays the extracted records.

### 3.7 Transition to our own FastAPI backend

The fake API exercise used an existing backend. The next exercise creates a backend that we control:

1. FastAPI defines our own endpoints.
2. Pydantic validates the request and response data.
3. A service layer implements business rules.
4. Streamlit calls our local FastAPI endpoints through a separate API client.
5. Automated tests verify the backend behavior.

The next project is `fullstack-employee`, located beside `fake-api-streamlit` under the same workshop root. The first project teaches how to consume an existing API; the second teaches how to build an API and consume it from a frontend.

## 4. Layered project structure

The `fullstack-employee` folder is already present under the common workshop root. Add the backend, frontend, and test files inside it.

```text
python-fullstack-workshop/
|
|-- requirements.txt
|-- .venv/
|
|-- fake-api-streamlit/
|   |-- api_client.py
|   |-- streamlit_app.py
|
|-- fullstack-employee/
    |-- basic_math.py
    |
    |-- backend/
    |   |-- __init__.py
    |   |-- main.py
    |   |-- schemas.py
    |   |-- service.py
    |
    |-- frontend/
    |   |-- api_client.py
    |   |-- streamlit_app.py
    |
    |-- tests/
        |-- test_basic_math.py
        |-- test_api.py
```

### 4.1 Why separate files?

- **`backend/main.py`**
  - Responsibility: Defines FastAPI routes and translates service errors into HTTP responses
- **`backend/schemas.py`**
  - Responsibility: Defines request and response data models
- **`backend/service.py`**
  - Responsibility: Implements business rules and data operations
- **`frontend/api_client.py`**
  - Responsibility: Sends HTTP requests and handles network/API errors
- **`frontend/streamlit_app.py`**
  - Responsibility: Displays the user interface and handles user interactions
- **`tests/test_api.py`**
  - Responsibility: Checks important backend behaviors automatically

### 4.2 Create the required files

The folders were created at the beginning. Now create the files in VS Code or another editor using the exact names shown in the project structure.

Create an empty `backend/__init__.py` file. This allows Python to treat `backend` as a package.

## 5. Build the FastAPI backend

### 5.1 Define request and response schemas

Create `fullstack-employee/backend/schemas.py`:

```python
from typing import Literal

from pydantic import BaseModel, Field

Department = Literal["Engineering", "HR", "Finance", "Sales"]

class EmployeeCreate(BaseModel):
    """Data a client must send to create an employee."""

    name: str = Field(min_length=2, max_length=60)
    department: Department
    salary: float = Field(gt=0, le=10_000_000)

class EmployeeOut(EmployeeCreate):
    """Data returned to clients after an employee is created or read."""

    id: int
```

**Explanation:**

- `EmployeeCreate` describes what the client is allowed to submit.
- `EmployeeOut` describes what the API returns, including the generated ID.
- `Field` adds validation constraints.
- `Literal` restricts the department to the supported options.
- A response schema helps make the API contract explicit.

### 5.2 Implement the business service layer

Create `fullstack-employee/backend/service.py`:

```python
from backend.schemas import EmployeeCreate

# This dictionary simulates a data store for the workshop.
# A real application should use a persistent database.
_employees: dict[int, dict] = {}
_next_employee_id = 1

def reset_employees() -> None:
    """Restore predictable sample data for demos and automated tests."""
    global _employees, _next_employee_id

    _employees = {
        1: {
            "id": 1,
            "name": "Ananya",
            "department": "Engineering",
            "salary": 75000.0,
        },
        2: {
            "id": 2,
            "name": "Rohan",
            "department": "Finance",
            "salary": 65000.0,
        },
    }
    _next_employee_id = 3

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
```

**Business rule used in the demo:** An employee with the same name cannot be registered twice in the same department. The backend service enforces this rule whether the request comes from Streamlit, Swagger UI, a mobile app, or another client.

### 5.3 Define the FastAPI routes

Create `fullstack-employee/backend/main.py`:

```python
from fastapi import FastAPI, HTTPException, Query, Response, status

from backend.schemas import EmployeeCreate, EmployeeOut
from backend.service import (
    create_employee,
    delete_employee,
    get_employee,
    list_employees,
)

app = FastAPI(
    title="Full-Stack Employee API",
    description="FastAPI backend used by the Workshop Streamlit workshop",
    version="1.0.0",
)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/employees", response_model=list[EmployeeOut])
def read_employees(
    search: str | None = Query(default=None, max_length=60),
):
    return list_employees(search)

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
```

Create an empty `backend/__init__.py` file so Python treats `backend` as a package.

### 5.4 Start and verify the backend

From the `python-fullstack-workshop` root, first change directory to `fullstack-employee`, then run this command:

```bash
cd fullstack-employee
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

Open:

- Health check: <http://127.0.0.1:8000/health>
- Employee list: <http://127.0.0.1:8000/employees>
- API documentation: <http://127.0.0.1:8000/docs>

Expected initial employee list contains Ananya and Rohan.

## 6. Create the frontend API client

### 6.1 Why use a separate API client?

The Streamlit page should focus on the user experience. HTTP details, URLs, timeouts, and response errors are easier to manage in a separate API-client module. It also makes the code reusable if another Python screen needs to call the same backend.

### 6.2 Implement the API client

Create `fullstack-employee/frontend/api_client.py`:

```python
import os

import httpx

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")

class APIError(Exception):
    """Readable error raised when the backend cannot complete a request."""

def _request(method: str, path: str, **kwargs):
    url = f"{API_BASE_URL}{path}"

    try:
        response = httpx.request(
            method=method,
            url=url,
            timeout=5.0,
            **kwargs,
        )
    except httpx.RequestError as exc:
        raise APIError(
            f"Cannot connect to the API at {API_BASE_URL}. "
            "Check that the FastAPI server is running."
        ) from exc

    if response.is_error:
        try:
            detail = response.json().get("detail", response.text)
        except ValueError:
            detail = response.text

        raise APIError(f"API error {response.status_code}: {detail}")

    if response.status_code == 204:
        return None

    return response.json()

def get_employees(search: str | None = None) -> list[dict]:
    params = {"search": search} if search else None
    return _request("GET", "/employees", params=params)

def add_employee(employee: dict) -> dict:
    return _request("POST", "/employees", json=employee)

def remove_employee(employee_id: int) -> None:
    _request("DELETE", f"/employees/{employee_id}")
```

**Important concepts:**

- `httpx.get()` or `httpx.request()` sends an HTTP request from Python.
- `json=employee` converts the Python dictionary into a JSON request body.
- `params=...` sends query parameters such as `?search=an`.
- `timeout=5.0` avoids waiting indefinitely for a response.
- `raise` through `APIError` lets the UI display a useful error message.
- `API_BASE_URL` can be changed without editing the source code.

## 7. Build the Streamlit frontend and connect it to FastAPI

Create `fullstack-employee/frontend/streamlit_app.py`:

```python
import streamlit as st

from api_client import APIError, add_employee, get_employees, remove_employee

st.set_page_config(page_title="Employee Management", layout="wide")
st.title("Employee Management Portal")
st.caption("Streamlit frontend connected to a FastAPI backend")

# -------------------------
# Create employee form
# -------------------------
with st.form("create_employee_form", clear_on_submit=True):
    st.subheader("Register a new employee")
    left, right = st.columns(2)

    with left:
        name = st.text_input("Employee name")
        department = st.selectbox(
            "Department",
            ["Engineering", "HR", "Finance", "Sales"],
        )

    with right:
        salary = st.number_input(
            "Monthly salary",
            min_value=1.0,
            value=30000.0,
            step=1000.0,
        )

    submitted = st.form_submit_button("Save employee")

if submitted:
    if len(name.strip()) < 2:
        st.error("Enter a name with at least two characters.")
    else:
        new_employee = {
            "name": name.strip(),
            "department": department,
            "salary": float(salary),
        }

        try:
            created = add_employee(new_employee)
            st.success(f"Employee {created['name']} saved. ID: {created['id']}")
        except APIError as exc:
            st.error(str(exc))

st.divider()

# -------------------------
# Search and list employees
# -------------------------
st.subheader("Employee directory")
search_text = st.text_input("Search by employee name or department")

try:
    employees = get_employees(search_text.strip() or None)

    col1, col2 = st.columns(2)
    col1.metric("Employees found", len(employees))

    if employees:
        total_salary = sum(item["salary"] for item in employees)
        col2.metric("Total monthly salary", f"{total_salary:,.2f}")
        st.dataframe(employees, use_container_width=True)

        # -------------------------
        # Delete employee
        # -------------------------
        st.subheader("Remove an employee")
        employee_options = {
            f"{item['id']} - {item['name']} ({item['department']})": item["id"]
            for item in employees
        }

        with st.form("delete_employee_form"):
            selected_label = st.selectbox(
                "Choose an employee",
                options=list(employee_options.keys()),
            )
            delete_submitted = st.form_submit_button("Delete selected employee")

        if delete_submitted:
            selected_id = employee_options[selected_label]
            try:
                remove_employee(selected_id)
                st.success(f"Employee ID {selected_id} deleted.")
                st.rerun()
            except APIError as exc:
                st.error(str(exc))
    else:
        st.info("No employees match this search.")

except APIError as exc:
    st.error(str(exc))
    st.info("Start the FastAPI backend in another terminal and refresh this page.")
```

### 7.1 How the integration works

1. A user enters employee details in the Streamlit form.
2. The user selects **Save employee**.
3. The frontend creates a Python dictionary from the form values.
4. `add_employee()` calls the API client.
5. The API client sends a POST request to `/employees` with a JSON body.
6. FastAPI validates the body against `EmployeeCreate`.
7. The route calls the service layer.
8. The service checks the duplicate-name business rule and creates a record.
9. FastAPI returns a JSON response with status 201.
10. Streamlit displays a success message and loads the employee list from the API.

### 7.2 What happens when an error occurs?

- **Name is too short**
  - Backend response or behavior: Validation error, normally 422
  - Frontend behavior: Displays the API error returned by the client
- **Department is invalid**
  - Backend response or behavior: Validation error, normally 422
  - Frontend behavior: Displays the API error
- **Duplicate employee in same department**
  - Backend response or behavior: 409 Conflict
  - Frontend behavior: Displays the business-rule message
- **Employee ID does not exist**
  - Backend response or behavior: 404 Not Found
  - Frontend behavior: Displays the API error
- **FastAPI is stopped**
  - Backend response or behavior: Connection error
  - Frontend behavior: Displays a connection message
- **API returns an empty list**
  - Backend response or behavior: 200 with `[]`
  - Frontend behavior: Displays “No employees match this search”

## 8. Run the full-stack application

Keep the root `.venv` activated. Run the following commands from the `python-fullstack-workshop` root.

### 8.1 Windows PowerShell

**Terminal 1 — Start FastAPI**

```powershell
cd fullstack-employee
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal 2 — Start Streamlit**

```powershell
cd fullstack-employee
python -m streamlit run frontend/streamlit_app.py
```

**Terminal 3 — Run automated tests**

```powershell
cd fullstack-employee
python -m pytest -q
```

### 8.2 Linux/macOS Terminal

**Terminal 1 — Start FastAPI**

```bash
cd fullstack-employee
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal 2 — Start Streamlit**

```bash
cd fullstack-employee
python -m streamlit run frontend/streamlit_app.py
```

**Terminal 3 — Run automated tests**

```bash
cd fullstack-employee
python -m pytest -q
```

### 8.3 Open the applications

- **Streamlit frontend**
  - URL: <http://localhost:8501>
- **FastAPI backend**
  - URL: <http://127.0.0.1:8000>
- **FastAPI Swagger UI**
  - URL: <http://127.0.0.1:8000/docs>
- **FastAPI health check**
  - URL: <http://127.0.0.1:8000/health>

> Run the frontend and backend in separate terminals. Closing the terminal running either application stops that application.

## 9. Testing fundamentals: why do we need testing?

Before testing a FastAPI application, understand testing with a very small Python function. Testing means checking whether our code produces the expected result for a given input.

### 9.1 Why is testing important?

- **Find errors early:** Detect mistakes before users experience them.
- **Check expected behavior:** Confirm that a function or API returns the correct result.
- **Avoid regression:** After changing code, verify that previously working features still work.
- **Reduce repeated manual work:** Automated tests can repeat the same checks quickly.
- **Build confidence:** Developers can make changes more safely when important behavior is covered by tests.

### 9.2 Common types of testing

| Type | Beginner-friendly meaning | Example |
|---|---|---|
| Manual testing | A person checks the application | Open the app and click Save |
| Automated testing | Code performs checks automatically | Run a pytest test |
| Unit testing | Test one small function or component | Test an `add()` function |
| Integration testing | Test multiple components working together | Test a FastAPI route with its service |
| End-to-end testing | Test a complete user workflow | Submit a form in Streamlit and verify the result |

### 9.3 First testing example: test a simple Python function

Before testing FastAPI, test a normal Python function. This helps participants understand the purpose of a test, an assertion, and a pass/fail result without involving an API.

Create `fullstack-employee/basic_math.py`:

```python
def add(a: int, b: int) -> int:
    return a + b
```

Create `fullstack-employee/tests/test_basic_math.py`:

```python
from basic_math import add


def test_add_two_numbers():
    result = add(2, 3)

    assert result == 5
```

**Understand the test**

- `test_add_two_numbers`: A test function. pytest discovers functions whose names start with `test_`.
- `add(2, 3)`: Calls the real function with sample inputs.
- `result`: Stores the returned value.
- `assert result == 5`: Checks the expected result. If the condition is true, the test passes. If false, the test fails.

Run this command from the `fullstack-employee` folder, with the root `.venv` activated:

```bash
python -m pytest tests/test_basic_math.py -v
```

Expected result:

```text
tests/test_basic_math.py::test_add_two_numbers PASSED
```

The exact timing and summary text can vary by pytest version.

**Try a failure deliberately:** Temporarily change the assertion to `assert result == 10` and run the test again. It should fail because the function returns `5`, not `10`. Change the assertion back to `5` after the demonstration.

### 9.4 What did we learn?

1. A test supplies input to a piece of code.
2. The code runs and produces a result.
3. `assert` compares the actual result with the expected result.
4. pytest reports whether the test passed or failed.
5. The same approach can be used to test business logic and API behavior.

**Transition to FastAPI testing:** The simple example tested one Python function. Next, we will test a complete FastAPI route by sending HTTP requests to the application using FastAPI's `TestClient`.

---

## 10. Automated API testing with pytest

### 10.1 What is automated testing?

**Automated testing** runs code that checks whether an application behaves as expected. Instead of manually repeating the same request and checking the response, tests perform the checks and report pass or fail.

### 10.2 What is pytest?

**pytest** is a Python testing framework. It discovers test files and functions using common naming conventions, executes them, and reports the results.

### 10.3 What is FastAPI TestClient?

`TestClient` lets tests send requests to a FastAPI application without starting a separate Uvicorn process or making a real network connection. It is useful for API route tests. It does not replace a browser-level end-to-end test of the full Streamlit experience.

### 10.4 Create the API test file

Create `fullstack-employee/tests/test_api.py`:

```python
import pytest
from fastapi.testclient import TestClient

from backend.main import app
from backend.service import reset_employees

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_data_before_each_test():
    """Give each test the same predictable starting data."""
    reset_employees()

def test_list_employees_returns_seed_data():
    response = client.get("/employees")

    assert response.status_code == 200
    assert len(response.json()) == 2

def test_create_employee_returns_201():
    payload = {
        "name": "Meera",
        "department": "Engineering",
        "salary": 55000,
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 201
    assert response.json()["name"] == "Meera"
    assert response.json()["id"] == 3

def test_invalid_salary_returns_422():
    payload = {
        "name": "Kiran",
        "department": "HR",
        "salary": -100,
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 422

def test_duplicate_employee_returns_409():
    payload = {
        "name": "Ananya",
        "department": "Engineering",
        "salary": 80000,
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 409
    assert "already exists" in response.json()["detail"]

def test_search_filters_employees():
    response = client.get("/employees", params={"search": "finance"})

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Rohan"

def test_delete_employee_returns_204():
    response = client.delete("/employees/1")

    assert response.status_code == 204

    missing_response = client.get("/employees/1")
    assert missing_response.status_code == 404
```

### 10.5 Run the tests

```bash
cd fullstack-employee
python -m pytest -q
```

Expected result: all six tests pass. The exact display of the pytest summary may vary by installed version.

### 10.6 Understand each test

- **`test_list_employees_returns_seed_data`**
  - What it checks: GET endpoint returns the expected starting records
- **`test_create_employee_returns_201`**
  - What it checks: Valid employee data creates a record
- **`test_invalid_salary_returns_422`**
  - What it checks: Pydantic validation rejects a negative salary
- **`test_duplicate_employee_returns_409`**
  - What it checks: Business logic rejects a duplicate in the same department
- **`test_search_filters_employees`**
  - What it checks: Search query filters the results
- **`test_delete_employee_returns_204`**
  - What it checks: Delete succeeds and the removed employee is no longer found

## 11. End-to-end testing checklist

### 10.1 What is end-to-end testing?

**End-to-end (E2E) testing** checks a user workflow across the connected parts of an application. For this workshop, test through the Streamlit browser interface while the real FastAPI server is running.

### 10.2 Manual E2E test scenario

- **1**
  - User action: Start FastAPI and Streamlit
  - Expected result: Both applications start without errors
- **2**
  - User action: Open the Streamlit page
  - Expected result: Employee Management Portal is displayed
- **3**
  - User action: View the employee directory
  - Expected result: Ananya and Rohan are displayed
- **4**
  - User action: Register Meera in Engineering
  - Expected result: Success message appears and Meera is listed
- **5**
  - User action: Search for `Finance`
  - Expected result: Rohan is shown
- **6**
  - User action: Search for a value that does not exist
  - Expected result: Empty-result message is shown
- **7**
  - User action: Register Ananya in Engineering again
  - Expected result: Duplicate business-rule error is shown
- **8**
  - User action: Delete an employee from the UI
  - Expected result: Success message appears and the employee disappears after refresh
- **9**
  - User action: Stop FastAPI and refresh Streamlit
  - Expected result: A readable API connection error appears
- **10**
  - User action: Restart FastAPI and refresh Streamlit
  - Expected result: The UI can communicate with the backend again

### 10.3 API checks through Swagger UI

Open <http://127.0.0.1:8000/docs> and verify:

- `GET /employees` returns the employee collection.
- `POST /employees` creates a valid employee and returns 201.
- An invalid request returns 422.
- A duplicate employee returns 409.
- `GET /employees/9999` returns 404 when that ID does not exist.
- `DELETE /employees/1` returns 204 when the record exists.

### 10.4 Test using a second client

A useful classroom demonstration is to create a record through Swagger UI and then refresh the Streamlit page. The new record should appear because both clients communicate with the same running FastAPI process and its in-memory data store.

## 12. Environment configuration

The API URL is read from the `API_BASE_URL` environment variable. The default is `http://127.0.0.1:8000`.

**Windows PowerShell**

```powershell
$env:API_BASE_URL = "http://127.0.0.1:8000"
python -m streamlit run frontend/streamlit_app.py
```

**Linux/macOS Terminal**

```bash
export API_BASE_URL="http://127.0.0.1:8000"
python -m streamlit run frontend/streamlit_app.py
```

For a different local port, change both the Uvicorn port and `API_BASE_URL` accordingly. If FastAPI runs on another computer or VM, use that computer's reachable IP address or DNS name, and configure firewall/network access deliberately. Do not expose a development server to an untrusted network without appropriate security controls.

## 13. Simple versus production-ready implementation

This workshop intentionally uses an in-memory store so that participants can focus on the API, frontend integration, business rules, and testing.

- **In-memory Python dictionary**
  - Production consideration: Use a persistent database such as PostgreSQL or MySQL
- **No user login**
  - Production consideration: Add authentication and role-based authorization where required
- **Local HTTP**
  - Production consideration: Use HTTPS and secure deployment configuration
- **Basic input validation**
  - Production consideration: Add domain-specific validation, authorization, and audit requirements
- **One backend process**
  - Production consideration: Plan for deployment, health checks, logs, monitoring, and scaling
- **Basic error display**
  - Production consideration: Add structured logging and consistent error responses
- **Manual browser test**
  - Production consideration: Add repeatable UI/E2E automation for critical workflows
- **Development `--reload`**
  - Production consideration: Do not use reload mode in production

**Important data limitation:** The sample employee records reset whenever the FastAPI process restarts. The in-memory dictionary is for training only and is not a safe multi-user or production database.

## 14. Common issues and troubleshooting

- **`ModuleNotFoundError: No module named 'backend'`**
  - Likely cause: Command run from the wrong folder or package file missing
  - Resolution: Run Uvicorn from the project root and create `backend/__init__.py`
- **`ModuleNotFoundError: No module named 'httpx'`**
  - Likely cause: Package missing from the active environment
  - Resolution: Activate `.venv` and install `requirements.txt`
- **Streamlit cannot import `api_client`**
  - Likely cause: App file not in the expected folder or command run from a different project copy
  - Resolution: Confirm `frontend/api_client.py` exists beside `frontend/streamlit_app.py` and run from project root
- **Streamlit says it cannot connect to API**
  - Likely cause: FastAPI is not running or URL is incorrect
  - Resolution: Start Uvicorn and check `API_BASE_URL`
- **API returns 422**
  - Likely cause: Request body does not match the schema
  - Resolution: Review required fields, types, department options, and salary range
- **API returns 409**
  - Likely cause: Duplicate name in the same department
  - Resolution: Use a different name or department for the exercise
- **API returns 404**
  - Likely cause: Requested employee ID does not exist
  - Resolution: Check the ID or create the employee first
- **Tests fail because data changed**
  - Likely cause: State was not reset before tests
  - Resolution: Keep the `reset_data_before_each_test` fixture
- **Port already in use**
  - Likely cause: Another process has occupied 8000 or 8501
  - Resolution: Stop the other process or select another port
- **Changes are not visible**
  - Likely cause: Old process/browser page is still running
  - Resolution: Check the server terminal, save the file, and refresh the page

## 15. Workshop hands-on exercises

### Beginner exercise

1. Start both applications.
2. Register an employee from the Streamlit page.
3. Verify the employee in Swagger UI.
4. Search by department.
5. Delete the employee using the Streamlit interface.

### Intermediate exercise

1. Add a new allowed department to `backend/schemas.py` and the Streamlit select box.
2. Add a business rule that rejects salaries below a chosen training threshold. Return a clear error to the UI.
3. Add a GET endpoint that returns the total number of employees.
4. Add a test for the new business rule.
5. Verify that the same rule is enforced when data is sent through Swagger UI, not only through Streamlit.

### Challenge exercise

Add an employee update operation:

- Create an `EmployeeUpdate` Pydantic model.
- Add a `PUT` or `PATCH` endpoint.
- Implement the update rule inside `service.py`.
- Add an update function to `api_client.py`.
- Add an update form to Streamlit.
- Write tests for a successful update and an unknown employee ID.

## 16. Suggested trainer delivery plan

- **1**
  - Topic: Review frontend/backend and API flow
  - Suggested activity: Draw the architecture and identify each component
- **2**
  - Topic: Layered project structure
  - Suggested activity: Create folders and explain responsibility of each file
- **3**
  - Topic: Schemas and business logic
  - Suggested activity: Run the backend and demonstrate valid, invalid, and duplicate requests
- **4**
  - Topic: API client
  - Suggested activity: Explain HTTPX, URL, JSON body, timeout, and error handling
- **5**
  - Topic: Streamlit integration
  - Suggested activity: Build the form, list, search, and delete flow
- **6**
  - Topic: Automated testing
  - Suggested activity: Run pytest and explain assertions and fixtures
- **7**
  - Topic: End-to-end testing
  - Suggested activity: Participants execute the full browser workflow
- **8**
  - Topic: Extension and review
  - Suggested activity: Add one business rule or endpoint as a team exercise

## 17. Workshop recap

- **Frontend**
  - Key takeaway: User-facing interface; Streamlit in this workshop
- **Backend**
  - Key takeaway: API and application processing; FastAPI in this workshop
- **API client**
  - Key takeaway: Sends HTTP requests and interprets responses
- **Schema**
  - Key takeaway: Defines and validates the shape of data
- **Business logic**
  - Key takeaway: Enforces domain rules in the backend service layer
- **HTTPX**
  - Key takeaway: Python HTTP client used to call the API
- **pytest**
  - Key takeaway: Runs automated tests
- **TestClient**
  - Key takeaway: Tests FastAPI routes without starting a live network server
- **E2E test**
  - Key takeaway: Verifies the workflow through the running UI and backend
- **Persistent storage**
  - Key takeaway: A database is needed when data must survive process restarts

**Final weekend outcome:** Participants have built a small full-stack employee application: Streamlit collects input, HTTPX sends requests, FastAPI validates and handles them, the service layer enforces a business rule, and tests verify important API behaviors.

## 18. Official references

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI Request Body and Pydantic Models](https://fastapi.tiangolo.com/tutorial/body/)
- [FastAPI Testing and TestClient](https://fastapi.tiangolo.com/tutorial/testing/)
- [FastAPI Manual Server / Uvicorn](https://fastapi.tiangolo.com/deployment/manually/)
- [Pydantic Documentation](https://docs.pydantic.dev/latest/)
- [HTTPX Documentation](https://www.python-httpx.org/)
- [Streamlit Basic Concepts](https://docs.streamlit.io/get-started/fundamentals/main-concepts)
- [Streamlit Forms](https://docs.streamlit.io/develop/api-reference/execution-flow/st.form)
- [Streamlit App Testing](https://docs.streamlit.io/develop/concepts/app-testing/get-started)
- [pytest Documentation](https://docs.pytest.org/)
