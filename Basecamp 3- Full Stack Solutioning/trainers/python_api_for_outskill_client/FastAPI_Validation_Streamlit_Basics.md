# Saturday Training Notes: Fake API Calls, FastAPI CRUD, Validation, and Streamlit

> **Training date:** Saturday, 19 December 2026  
> **Prepared / updated:** Saturday, 19 December 2026  

> **Audience:** Mixed-level participants (beginners to developers with some Python experience)
> **Suggested duration:** Full-day workshop
> **Operating systems covered:** Windows 10/11, Ubuntu/Linux, and macOS
> **Main outcome:** First consume an existing fake API, then build a FastAPI service, validate incoming data, and create a separate Streamlit UI prototype.

---

## 1. Saturday learning objectives

By the end of the session, participants should be able to:

1. Understand how a client calls an existing API before learning how to build one.
2. Call a public fake REST API from Python using the `requests` library.
3. Create and run a basic FastAPI application.
4. Understand the five common REST methods: GET, POST, PUT, PATCH, and DELETE; also understand path parameters, query parameters, request bodies, and JSON responses.
5. Validate incoming data with Pydantic models and understand common HTTP status codes.
6. Explore an API through FastAPI's interactive Swagger UI.
7. Build Streamlit interfaces using text inputs, number inputs, buttons, forms, columns, and tables.
8. Keep each workshop example in its own project folder with its own dependencies.
9. Run the same Python examples on Windows and non-Windows operating systems.

## 2. Prerequisites for a mixed-level class

Participants do not need previous FastAPI or Streamlit experience. They should ideally have the following:

- **Python**
  - Required level: Basic
  - Why it is useful: Variables, lists, dictionaries, functions, and imports
- **JSON**
  - Required level: Beginner
  - Why it is useful: Understand how data is sent between applications
- **HTTP**
  - Required level: Beginner
  - Why it is useful: Recognize GET, POST, request, response, and status code
- **Command line**
  - Required level: Basic
  - Why it is useful: Create folders, activate environments, and run applications
- **Code editor**
  - Required level: Basic
  - Why it is useful: Open and edit `.py` files; VS Code is recommended
- **Git**
  - Required level: Optional
  - Why it is useful: Useful for sharing and version-controlling the exercise

### 2.1 Python concepts to revise

```python
# Variables
employee_name = "Meera"
salary = 55000

# Dictionary: a collection of key-value pairs
employee = {"name": employee_name, "salary": salary}

# List: a collection of values
employees = [employee]

# Function

def calculate_annual_salary(monthly_salary):
    return monthly_salary * 12

print(calculate_annual_salary(salary))
```

### 2.2 Install or verify the tools

- Install regular **64-bit CPython 3.14** using the official Windows instructions below.
- Install [Visual Studio Code](https://code.visualstudio.com/) or use another Python editor.
- Use Command Prompt or PowerShell on Windows, and Terminal on Linux/macOS.
- Internet access is required for the first package installation.

## Python 3.14 installation — official Windows method

> **Workshop standard:** Use the regular 64-bit CPython 3.14 build. Do not select a free-threaded build (often labelled `3.14t`) or the embeddable ZIP package.

### A. Download from the official Python website

1. Open the official [Python downloads page](https://www.python.org/downloads/windows/).
2. Use the **Python install manager** download offered by python.org. The current Windows documentation recommends this manager; it is the official CPython distribution path.
3. Run the downloaded installer and complete the installation. If Windows asks whether to add the Python commands directory to PATH, allow it if you want to use the `python` command directly. The `py` launcher can be used even when you do not add that directory to PATH.
4. Open a **new** Command Prompt or PowerShell window after installation.
5. Install the regular Python 3.14 runtime using the launcher:

```cmd
py install 3.14
```

If `py` is not recognized immediately after installing the manager, close and reopen the terminal. If it remains unavailable, restart Windows and check the installation manager setup before continuing.

Official references:

- [Python for Windows downloads](https://www.python.org/downloads/windows/)
- [Python 3.14 — Using Python on Windows](https://docs.python.org/3.14/using/windows.html)
- [Python 3.14 release information](https://www.python.org/downloads/release/python-3140/)

### B. Verify the installation

Run these commands in a new Command Prompt:

```cmd
py list
py -0p
py -3.14 --version
py -3.14 -c "import sys, struct; print(sys.version); print(sys.executable); print(struct.calcsize('P') * 8, 'bit'); print('ABI flags:', sys.abiflags)"
```

`py list` is the Python install manager's runtime listing command. `py -0p` is also useful with the older launcher. The version should begin with `3.14` and the architecture should report `64 bit`. Do not use a runtime whose version or executable identifies it as free-threaded (`3.14t`).

If `py -3.14` is not recognized by your particular install-manager configuration, use the exact 3.14 runtime shown by `py list` and follow the current [Windows usage documentation](https://docs.python.org/3.14/using/windows.html) for selecting it.

### C. Important: recreate old virtual environments

A virtual environment keeps the Python version with which it was created. If you already created `.venv` using Python 3.12 or another version, do not try to convert it to 3.14. Deactivate it, delete that project's `.venv` folder, and create it again with Python 3.14 using the commands in the project setup section below.

### D. Install Python on Linux/macOS

Use the official Python downloads page for your operating system: [python.org/downloads](https://www.python.org/downloads/). After installing Python 3.14, verify it with `python3.14 --version`. On systems where the command is named `python3`, verify that it reports Python 3.14 before creating the environment.


## 3. Create the Saturday workspace and separate mini-projects

Each topic has its own project folder. This keeps source files and Python packages separate, makes troubleshooting easier, and lets participants revisit one feature without changing another project.

### 3.1 Project list

Create one parent folder named `saturday-python-workshop`. Inside it, create these five independent projects:

```text
saturday-python-workshop/
|
|-- 01_fake_api_client/
|   |-- README.md
|   |-- main.py
|   |-- requirements.txt
|   `-- .venv/
|
|-- 02_fastapi_hello/
|   |-- README.md
|   |-- main.py
|   |-- requirements.txt
|   `-- .venv/
|
|-- 03_fastapi_employee_crud_validation/
|   |-- README.md
|   |-- main.py
|   |-- requirements.txt
|   `-- .venv/
|
|-- 04_streamlit_hello/
|   |-- README.md
|   |-- app.py
|   |-- requirements.txt
|   `-- .venv/
|
`-- 05_streamlit_employee_prototype/
    |-- README.md
    |-- app.py
    |-- requirements.txt
    `-- .venv/
```

The downloadable project ZIP already contains these folders and README explanations. Extract it, then open the relevant project folder in VS Code. The `.venv` directories are created when participants run each project; they are not included in the ZIP. A `FEATURE_REFERENCE.md` file at the top of the extracted bundle summarizes which concepts are taught in each folder.

**What each project teaches:**

1. `01_fake_api_client` — consume an existing API; no backend is created by the participant.
2. `02_fastapi_hello` — create a small API and understand routes.
3. `03_fastapi_employee_crud_validation` — create an employee CRUD API with request and response models.
4. `04_streamlit_hello` — build a first browser-based interface using Python.
5. `05_streamlit_employee_prototype` — build a slightly larger UI with forms, session state, filtering, and a table.

### 3.2 Create the parent folder and project folders

**Windows PowerShell**

```powershell
mkdir saturday-python-workshop
cd saturday-python-workshop
mkdir 01_fake_api_client, 02_fastapi_hello, 03_fastapi_employee_crud_validation, 04_streamlit_hello, 05_streamlit_employee_prototype
```

**Windows Command Prompt**

```bat
mkdir saturday-python-workshop
cd saturday-python-workshop
mkdir 01_fake_api_client
mkdir 02_fastapi_hello
mkdir 03_fastapi_employee_crud_validation
mkdir 04_streamlit_hello
mkdir 05_streamlit_employee_prototype
```

**Ubuntu/Linux/macOS Terminal**

```bash
mkdir -p saturday-python-workshop/{01_fake_api_client,02_fastapi_hello,03_fastapi_employee_crud_validation,04_streamlit_hello,05_streamlit_employee_prototype}
cd saturday-python-workshop
```

If brace expansion is not supported by your shell, create the folders one by one using `mkdir folder_name`.

### 3.3 Create a virtual environment inside each project

A virtual environment (`.venv`) stores packages for one project. The workshop intentionally uses a separate environment for each mini-project.

**Windows PowerShell — example for Project 01**

```powershell
cd 01_fake_api_client
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation scripts, run this in the same PowerShell window and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt — example for Project 01**

```bat
cd 01_fake_api_client
py -3.14 -m venv .venv
.venv\Scripts\activate.bat
```

**Ubuntu/Linux/macOS — example for Project 01**

```bash
cd 01_fake_api_client
python3.14 -m venv .venv
source .venv/bin/activate
```

To leave an environment, run `deactivate`. To prepare another project, return to the `saturday-python-workshop` parent folder, enter the other project folder (for example, `cd ..` then `cd 02_fastapi_hello`), and repeat the same operating-system-specific commands. The commands above use Project 01 as the example; replace its folder name with the project you are setting up. Do not copy one project's `.venv` into another project.

### 3.4 Verify Python and install packages per project

After activating a project's environment, verify it with `python --version` and `python -c "import sys; print(sys.executable)"`. It must report Python 3.14 and point inside that project's `.venv`. Each project has its own `requirements.txt`; install only the requirements listed for the project you are running.

```bash
python -m pip install --upgrade pip
python -m pip install --only-binary=:all: -r requirements.txt
```

Run these commands after activating that project's `.venv`.

> **Trainer note:** Participants can complete the projects one at a time. Do not install every package globally. If an import fails, check that the correct project folder and virtual environment are active.

## 4. Web application and API fundamentals

### 4.1 What is a client?

A **client** is an application that requests information or a service. Examples include a browser, a mobile application, a React frontend, or a Streamlit application.

### 4.2 What is a backend?

A **backend** is the server-side part of an application. It receives requests, applies rules, accesses data, and sends responses. FastAPI is one framework used to build Python backends.

### 4.3 What is an API?

An **Application Programming Interface (API)** is a defined way for one software application to communicate with another. A web API commonly uses HTTP and exchanges data in JSON format.

### 4.4 Request and response flow

```text
User
  |
  v
Frontend / Client
  |
  |  HTTP request (method, URL, headers, optional JSON body)
  v
Backend API Server
  |
  |  Validate input -> run application code -> prepare result
  v
HTTP response (status code, headers, JSON body)
  |
  v
Frontend displays the result
```

### 4.5 Important HTTP methods

- **GET**
  - Meaning: Read data
  - Common use: Get all employees or one employee
- **POST**
  - Meaning: Create data
  - Common use: Add a new employee
- **PUT**
  - Meaning: Replace the resource's editable fields with the complete object sent by the client
  - Common use: Replace an employee's name, department, and salary together
- **PATCH**
  - Meaning: Partially update a resource; only supplied fields change
  - Common use: Change only an employee's salary while keeping the name and department unchanged
- **DELETE**
  - Meaning: Remove data
  - Common use: Delete an employee

### 4.6 Common HTTP status codes

- **200**
  - Meaning: OK
  - Example: A GET request succeeded
- **201**
  - Meaning: Created
  - Example: A new employee was created
- **204**
  - Meaning: No Content
  - Example: A delete operation succeeded with no response body
- **400**
  - Meaning: Bad Request
  - Example: The request is malformed or cannot be processed
- **401**
  - Meaning: Unauthorized
  - Example: Authentication is required or invalid
- **403**
  - Meaning: Forbidden
  - Example: The user is authenticated but not allowed to perform the action
- **404**
  - Meaning: Not Found
  - Example: The employee ID does not exist
- **409**
  - Meaning: Conflict
  - Example: The request conflicts with existing data, such as a duplicate employee
- **422**
  - Meaning: Unprocessable Content
  - Example: The request data failed validation
- **500**
  - Meaning: Internal Server Error
  - Example: An unexpected backend error occurred

## 5. Project 01: Call a fake REST API using Python (GET only)

Before creating our own backend with FastAPI, first learn how to consume an API that already exists. This gives participants the client-side view of API communication.

### 5.1 Definition: What is a fake REST API?

A **fake REST API** is a practice service that returns sample data. It behaves like a web API, but it is intended for learning, demos, and testing rather than storing real business records.

For this exercise, use **JSONPlaceholder**:

- Website: <https://jsonplaceholder.typicode.com/>
- No account or API key is required for the public examples.
- The service returns sample posts and user information.
- This project deliberately uses **GET requests only**. We will learn POST, PUT, PATCH, and DELETE when we build our own employee API in Project 03.

### 5.2 What is a GET request?

**GET** asks a server to return a resource. It is used to read data and should not be used to create, update, or delete a record.

We will call three read-only endpoints:

1. `GET /posts/1` — read one post using a path parameter.
2. `GET /posts?userId=1` — read posts filtered by a query parameter.
3. `GET /users/1` — read one user's details.

### 5.3 Request and response flow

```text
Python client (main.py)
        |
        | GET /posts/1
        | GET /posts?userId=1
        | GET /users/1
        v
JSONPlaceholder fake REST API
        |
        | HTTP status code + JSON response
        v
Python converts JSON into dictionaries / lists
        |
        v
Print selected values in the terminal
```

**Important distinction:** Python is the client. JSONPlaceholder is the server. The participant is consuming an existing API, not creating a server yet.

### 5.4 Create Project 01 files

Open the `01_fake_api_client` folder. Create these files.

**`requirements.txt`**

```text
requests
```

Install the dependency after creating and activating this project's own `.venv`:

```bash
python -m pip install --only-binary=:all: -r requirements.txt
OR,
python3 -m pip install --only-binary=:all: -r requirements.txt

```

**`main.py`**

```python
import requests
from requests.exceptions import RequestException

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_one_post(post_id: int) -> dict:
    """GET one sample post by its ID."""
    response = requests.get(
        f"{BASE_URL}/posts/{post_id}",
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def get_posts_for_user(user_id: int) -> list[dict]:
    """GET posts for one user using a query parameter."""
    response = requests.get(
        f"{BASE_URL}/posts",
        params={"userId": user_id},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def get_user(user_id: int) -> dict:
    """GET one user's profile by its ID."""
    response = requests.get(
        f"{BASE_URL}/users/{user_id}",
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def main() -> None:
    try:
        print("1. GET one post")
        post = get_one_post(1)
        print("Post ID:", post["id"])
        print("Title:", post["title"])
        print("Body:", post["body"])

        print("\n2. GET posts for user 1")
        posts = get_posts_for_user(1)
        print("Number of posts returned:", len(posts))
        for item in posts[:3]:
            print(f"- Post {item['id']}: {item['title']}")

        print("\n3. GET user details")
        user = get_user(1)
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("City:", user["address"]["city"])

    except RequestException as error:
        print("Could not call the fake API. Check the internet connection.")
        print("Technical details:", error)


if __name__ == "__main__":
    main()
```

### 5.5 Run Project 01 on Windows

Open PowerShell or Command Prompt and move into the project folder.

**Windows PowerShell**

```powershell
cd saturday-python-workshop\01_fake_api_client
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --only-binary=:all: -r requirements.txt
python main.py
```

If PowerShell blocks activation, run this in the same window and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```bat
cd saturday-python-workshop\01_fake_api_client
py -3.14 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --only-binary=:all: -r requirements.txt
python main.py
```

### 5.6 Run Project 01 on Ubuntu/Linux/macOS

```bash
cd saturday-python-workshop/01_fake_api_client
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install --only-binary=:all: -r requirements.txt
python main.py
```

### 5.7 Understand the important code

- **`requests.get(url)`** sends an HTTP GET request to read data.
- **`params={"userId": user_id}`** adds a query parameter. For example, it creates a URL like `/posts?userId=1`.
- **`timeout=10`** prevents the client from waiting forever for a response.
- **`response.raise_for_status()`** raises an exception for unsuccessful HTTP responses (4xx or 5xx).
- **`response.json()`** converts a JSON response into Python dictionaries or lists.
- **`try/except RequestException`** handles connection and HTTP request errors.

### 5.8 Expected result and learning checkpoint

The terminal should display one post, a short list of posts for user 1, and the user's name, email, and city. Exact sample values are supplied by JSONPlaceholder.

Before moving to FastAPI, participants should be able to explain:

1. Which program is the client and which service is the server?
2. What is the purpose of an HTTP GET request?
3. What is the difference between a path parameter and a query parameter?
4. What does `response.json()` return in Python?
5. Why should a client set a timeout and handle request errors?

### 5.9 Practice tasks

- Change `get_one_post(1)` to `get_one_post(5)`.
- Change the user ID in `get_posts_for_user(1)` to `2`.
- Change `get_user(1)` to `get_user(2)` and compare the returned details.
- Add a function called `get_todo(todo_id)` that calls `GET /todos/{todo_id}`.

**Bridge to FastAPI:** In Project 01, Python called somebody else's API using GET. In Project 02, we will create our own API. In Project 03, we will build an employee API with GET, POST, PUT, PATCH, and DELETE operations.

## 6. FastAPI basics

### 6.1 Definition

**FastAPI** is a Python web framework for building APIs. It uses Python type hints to describe inputs and outputs, supports automatic request validation, and generates interactive API documentation.

### 6.2 Important FastAPI terms

- **Application**
  - Definition: The FastAPI object that represents the API
  - Example: `app = FastAPI()`
- **Route / endpoint**
  - Definition: A URL handled by a function
  - Example: `/employees`
- **Path parameter**
  - Definition: A value included in the URL path
  - Example: `/employees/10`
- **Query parameter**
  - Definition: An optional value after `?` in the URL
  - Example: `/employees?department=HR`
- **Request body**
  - Definition: Data sent with a request, commonly JSON
  - Example: `{"name": "Meera"}`
- **Response model**
  - Definition: A model that describes the response shape
  - Example: `response_model=Employee`
- **Uvicorn**
  - Definition: An ASGI server that runs the FastAPI application
  - Example: `uvicorn main:app --reload`
- **Swagger UI**
  - Definition: Interactive API documentation
  - Example: `/docs`

### 6.3 Create Project 02: First FastAPI application

Open the `02_fastapi_hello` folder. Create `requirements.txt` with the following content:

```text
fastapi
uvicorn
```

Create and activate this project folder’s own `.venv` using the commands in Section 3.3 (use `02_fastapi_hello` as the folder name). Then install the packages in this project’s virtual environment:

```bash
python -m pip install --only-binary=:all: -r requirements.txt
```

Create `main.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Saturday Training API")

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}
```

**Understand the code:**

- `FastAPI()` creates the API application.
- `@app.get("/")` registers a GET endpoint for the root URL.
- `home()` runs when a client calls that endpoint.
- The returned Python dictionary is converted to a JSON response.
- `{name}` is a path parameter. FastAPI reads it from the URL and validates its type.

### 6.4 Run Project 02

With the `02_fastapi_hello` folder open and its `.venv` activated, run:

```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Open these URLs in a browser:

- API home: <http://127.0.0.1:8000/>
- Hello endpoint: <http://127.0.0.1:8000/hello/Meera>
- Interactive Swagger UI: <http://127.0.0.1:8000/docs>
- Alternative documentation: <http://127.0.0.1:8000/redoc>

**Command explanation:**

- `main` means the Python file `main.py` (without `.py`).
- `app` means the variable named `app` inside that file.
- `--reload` restarts the server when code changes. Use it for local development, not production.
- `127.0.0.1` means the service is listening on the local computer only.

To stop the server, press `Ctrl+C` in the terminal running Uvicorn.

## 7. Request parameters: path, query, and body

### 7.1 Path parameter

The value is part of the URL.

```python
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return {"employee_id": employee_id}
```

Example URL: `http://127.0.0.1:8000/employees/25`

If a user sends `/employees/abc`, FastAPI reports a validation error because `employee_id` must be an integer.

### 7.2 Query parameter

A query parameter is normally used for filtering, searching, sorting, or pagination.

```python
@app.get("/search")
def search_employees(name: str = ""):
    return {"search_name": name}
```

Example URL: `http://127.0.0.1:8000/search?name=Meera`

### 7.3 Request body

A request body carries data, normally as JSON. POST requests commonly use a body to create a resource.

```json
{
  "name": "Meera",
  "department": "Engineering",
  "salary": 55000
}
```

FastAPI uses a Pydantic model to describe and validate the expected body. The next section demonstrates this approach.

## 8. Request and response validation with Pydantic

### 8.1 What is validation?

**Validation** checks whether incoming data follows the rules expected by the application. Examples include checking that a name is not blank, a salary is positive, and a department is one of the supported values.

### 8.2 What is Pydantic?

**Pydantic** is a Python data-validation library. FastAPI uses Pydantic models to parse and validate request data and to describe structured data.

### 8.3 Create Project 03: Employee CRUD API with validation

Open the `03_fastapi_employee_crud_validation` folder. This project demonstrates all five common REST operations for an employee resource.

**CRUD definition:** CRUD stands for Create, Read, Update, and Delete.

- **Create** — add a new employee using POST.
- **Read** — retrieve all employees or one employee using GET.
- **Update** — replace an employee using PUT or change selected fields using PATCH.
- **Delete** — remove an employee using DELETE.

**Create `requirements.txt`:**

```text
fastapi
uvicorn
```

Create and activate this project's own `.venv` using Section 3.3 (use `03_fastapi_employee_crud_validation` as the folder name), then install its dependencies:

```bash
python -m pip install --only-binary=:all: -r requirements.txt
```

Create `main.py` with the following complete example:

```python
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
next_employee_id = 3


@app.get("/")
def home():
    return {"message": "Employee CRUD API is running"}


@app.get("/employees", response_model=list[EmployeeOut])
def list_employees(search: str | None = Query(default=None, max_length=60)):
    records = list(employees.values())

    if search:
        search_text = search.casefold()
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
        **payload.model_dump(),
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
```




**Important storage note:** This example uses a Python dictionary as temporary in-memory storage. It is suitable for learning HTTP methods and validation. Records disappear when the server stops. A real application should use a persistent database.

### 8.4 Run and inspect Project 03

From the `03_fastapi_employee_crud_validation` folder, with its `.venv` activated, start the server:

```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```


# Employee CRUD API – High-Level Explanation for Freshers

## 1. Application Overview

- Build an Employee Management REST API using FastAPI.
- Manage employee information through HTTP requests.
- Perform CRUD operations (Create, Read, Update and Delete).
- Exchange information between client and server using JSON.
- Store employee information temporarily in a Python dictionary.

## 2. Import Required Libraries

- `Literal` – Restricts values to predefined options.
- `FastAPI` – Creates the REST API application.
- `HTTPException` – Handles API errors.
- `Query` – Defines and validates query parameters.
- `Response` – Creates HTTP responses.
- `status` – Provides standard HTTP status codes.
- `BaseModel` – Defines Pydantic data models.
- `Field` – Adds validation rules to model fields.
- `model_validator` – Performs additional validation on the complete model.

## 3. Initialize FastAPI Application

- Create the FastAPI application instance.
- Define the API title as Employee CRUD API.
- Specify the application version.
- Use the application instance to register API endpoints.

## 4. Define Employee Departments

- Define the permitted employee departments using `Literal`.
- Allow only Engineering, HR, Finance and Sales.
- Prevent users from submitting unsupported department names.

## 5. Create Employee Data Models

### EmployeeWrite Model

- Defines the required employee information.
- Used when creating a new employee.
- Used when replacing an existing employee using PUT.
- Validates employee name length.
- Validates department against predefined values.
- Ensures salary is greater than zero and within the maximum limit.

### EmployeePatch Model

- Defines employee fields for partial updates.
- Allows the client to send only the fields that need modification.
- Makes individual fields optional.
- Prevents explicitly supplied fields from containing null values.
- Uses a model validator to check the supplied fields.

### EmployeeOut Model

- Defines the employee response structure.
- Inherits common employee fields from EmployeeWrite.
- Adds the employee ID.
- Ensures API responses follow a consistent structure.

## 6. Initialize Employee Data

- Create a Python dictionary to store employee records.
- Use employee ID as the dictionary key.
- Store employee name, department and salary.
- Add initial sample employee records.
- Maintain a variable for generating the next employee ID.
- Data is stored in memory and resets when the application restarts.

## 7. Implement REST API Endpoints

### GET – Retrieve Employee Information

- Check whether the API is running.
- Retrieve all employee records.
- Search employees using name or department.
- Retrieve an individual employee using employee ID.
- Return HTTP 404 when the requested employee does not exist.

### POST – Create a New Employee

- Accept employee information from the client.
- Validate incoming data using Pydantic.
- Generate a new employee ID.
- Add the new employee to the dictionary.
- Return the newly created employee details.
- Return HTTP 201 (Created) after successful creation.

### PUT – Replace Employee Information

- Accept employee ID and complete employee information.
- Check whether the employee exists.
- Replace all editable employee fields.
- Preserve the existing employee ID.
- Return the updated employee information.
- Require all editable fields in the request.

### PATCH – Partially Update Employee Information

- Accept employee ID and selected employee fields.
- Check whether the employee exists.
- Identify only the fields supplied by the client.
- Update only the supplied fields.
- Keep other employee information unchanged.
- Use `exclude_unset=True` to ignore fields that were not supplied.
- Return HTTP 400 if the client does not provide any update fields.

### DELETE – Remove an Employee

- Accept employee ID.
- Check whether the employee exists.
- Remove the employee record from the dictionary.
- Return HTTP 204 (No Content) after successful deletion.
- Return HTTP 404 if the employee does not exist.

## 8. Important Concepts Covered

| Concept | Learning Outcome |
|---|---|
| FastAPI | Building REST APIs |
| Python Dictionary | Storing employee information |
| Pydantic | Validating incoming data |
| Python Classes | Organizing application data |
| Inheritance | Reusing existing model fields |
| Type Hints | Defining expected data types |
| Decorators | Registering API endpoints |
| Path Parameters | Passing employee ID through URL |
| Query Parameters | Searching employee records |
| JSON | Exchanging data between client and server |
| HTTP Status Codes | Communicating API results |
| Exception Handling | Handling invalid requests |
| CRUD Operations | Managing application data |

## 9. API Endpoint Summary

| HTTP Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/employees` | Retrieve all employees |
| GET | `/employees?search=HR` | Search employees |
| GET | `/employees/1` | Retrieve employee by ID |
| POST | `/employees` | Create a new employee |
| PUT | `/employees/1` | Replace employee information |
| PATCH | `/employees/1` | Partially update employee information |
| DELETE | `/employees/1` | Delete an employee |

## 10. Expected Learning Outcomes

After completing this example, participants should be able to:

- Understand the basic architecture of a REST API.
- Create API endpoints using FastAPI.
- Accept and return JSON data.
- Validate incoming data using Pydantic.
- Implement GET, POST, PUT, PATCH and DELETE operations.
- Handle invalid requests and missing employee records.
- Understand the difference between PUT and PATCH.
- Test REST APIs using Swagger UI and Postman.
- Understand how frontend applications communicate with backend APIs.

## 11. Trainer Discussion – Real-World Understanding

Consider an Employee Management System used by an organization.

- HR wants to view all employees – GET.
- HR wants to add a new employee – POST.
- HR wants to replace an employee's complete information – PUT.
- HR wants to change only an employee's salary – PATCH.
- HR wants to remove an employee record – DELETE.

**Remember:** FastAPI handles incoming requests, Pydantic validates the data, Python functions process the operations, and the dictionary temporarily stores employee information.



Open <http://127.0.0.1:8000/docs>. Swagger UI lists every endpoint and lets participants send GET, POST, PUT, PATCH, and DELETE requests from the browser.

**Endpoint reference:**

- `GET /employees` — read all employees. Optional query: `?search=eng`.
- `GET /employees/1` — read employee with ID 1.
- `POST /employees` — create a new employee. Returns **201 Created**.
- `PUT /employees/1` — replace all editable fields for employee 1.
- `PATCH /employees/1` — update only the fields included in the request body.
- `DELETE /employees/1` — delete employee 1. Returns **204 No Content**.

**Suggested Swagger UI practice sequence:**

1. Run `GET /employees` and review the two sample employees.
2. Run `POST /employees` with this JSON. The response contains the newly assigned ID (normally `3` in a fresh run).

```json
{
  "name": "Meera",
  "department": "Engineering",
  "salary": 55000
}
```

3. Run `GET /employees/3` to read the new employee.
4. Run `PUT /employees/3` with all editable fields. PUT replaces the full employee details.

```json
{
  "name": "Meera Kale",
  "department": "HR",
  "salary": 58000
}
```

5. Run `PATCH /employees/3` with only the salary field. Other fields remain unchanged.

```json
{
  "salary": 60000
}
```

6. Run `DELETE /employees/3` to remove the employee.
7. Run `GET /employees/3` again. It should return **404 Not Found**.

The sequence shows the difference between a full replacement (PUT) and a partial update (PATCH).

### 8.5 Try invalid data

Send this request through Swagger UI:

```json
{
  "name": "A",
  "department": "Engineering",
  "salary": -100
}
```

Expected result: **422 Unprocessable Content**. The `name` is too short and the salary is not greater than zero. The same validation rules apply to the complete data sent with PUT.

Now try an unsupported department:

```json
{
  "name": "Meera",
  "department": "Legal",
  "salary": 55000
}
```

Expected result: **422**, because `department` must match one of the allowed values. PATCH requests use the same rules for any fields that are supplied.

### 8.6 What the validation rules mean

- **`min_length=2`**
  - Rule: Minimum text length
  - Meaning: A one-character name is rejected
- **`max_length=60`**
  - Rule: Maximum text length
  - Meaning: Very long names are rejected
- **`gt=0`**
  - Rule: Greater than zero
  - Meaning: Salary must be positive
- **`le=10_000_000`**
  - Rule: Less than or equal to a limit
  - Meaning: Salary cannot exceed the example's upper bound
- **`Literal[...]`**
  - Rule: Allowed values
  - Meaning: Department must be one of the listed options
- **`response_model=Employee`**
  - Rule: Response shape
  - Meaning: The API documents and filters the response to the declared model

> **Important:** These are classroom rules, not recommended salary policies. A real business application should define limits and allowed values with its stakeholders.

## 9. Calling the Employee API without Swagger UI

Swagger UI is the easiest graphical testing tool for the first practice run. Participants can also use PowerShell on Windows or `curl` on Linux/macOS. Start the Project 03 server in one terminal before running these commands in a second terminal.

### 9.1 Windows PowerShell

**GET — read employees**

```powershell
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/employees"
```

**POST — create an employee**

```powershell
$body = @{
    name = "Kiran"
    department = "HR"
    salary = 48000
} | ConvertTo-Json

Invoke-RestMethod -Method Post `
    -Uri "http://127.0.0.1:8000/employees" `
    -ContentType "application/json" `
    -Body $body
```

**PUT — replace all employee fields**

```powershell
$body = @{
    name = "Kiran Sharma"
    department = "Finance"
    salary = 52000
} | ConvertTo-Json

Invoke-RestMethod -Method Put `
    -Uri "http://127.0.0.1:8000/employees/3" `
    -ContentType "application/json" `
    -Body $body
```

**PATCH — update only the salary**

```powershell
$body = @{ salary = 55000 } | ConvertTo-Json

Invoke-RestMethod -Method Patch `
    -Uri "http://127.0.0.1:8000/employees/3" `
    -ContentType "application/json" `
    -Body $body
```

**DELETE — remove the employee**

```powershell
Invoke-RestMethod -Method Delete -Uri "http://127.0.0.1:8000/employees/3"
```

Run the POST request before PUT, PATCH, and DELETE if using a fresh server, because those update/delete examples use employee ID `3`.

### 9.2 Ubuntu/Linux/macOS Terminal

**GET — read employees**

```bash
curl http://127.0.0.1:8000/employees
```

**POST — create an employee**

```bash
curl -X POST http://127.0.0.1:8000/employees \
  -H "Content-Type: application/json" \
  -d '{"name":"Kiran","department":"HR","salary":48000}'
```

**PUT — replace all employee fields**

```bash
curl -X PUT http://127.0.0.1:8000/employees/3 \
  -H "Content-Type: application/json" \
  -d '{"name":"Kiran Sharma","department":"Finance","salary":52000}'
```

**PATCH — update only the salary**

```bash
curl -X PATCH http://127.0.0.1:8000/employees/3 \
  -H "Content-Type: application/json" \
  -d '{"salary":55000}'
```

**DELETE — remove the employee**

```bash
curl -i -X DELETE http://127.0.0.1:8000/employees/3
```

**Windows note:** In PowerShell, `curl` may be an alias. Prefer `Invoke-RestMethod` as shown above or call `curl.exe` explicitly.

## 10. Streamlit basics

### 10.1 Definition

**Streamlit** is a Python framework for quickly building interactive web apps, dashboards, and prototypes. A developer writes a Python script using Streamlit commands; Streamlit starts a local web server and displays the interface in a browser.

### 10.2 Why use Streamlit?

- Build an interactive prototype without writing a separate HTML/CSS/JavaScript frontend.
- Collect user input through forms and widgets.
- Display tables, metrics, charts, and messages.
- Create proof-of-concept tools for data, AI, and business workflows.

# Difference Between Streamlit, HTML/CSS/JavaScript, React.js and Swagger UI

## 1. Introduction

All these technologies help us develop or interact with web applications, but their purposes are different.

- Streamlit – Builds web applications using Python.
- HTML – Defines webpage structure.
- CSS – Defines webpage design and appearance.
- JavaScript – Adds functionality and interactivity.
- React.js – Builds modern, interactive frontend applications.
- Swagger UI – Helps developers view and test REST APIs.
- FastAPI – Builds backend REST APIs.

## 2. High-Level Comparison

| Technology | Main Purpose | Language | Usage |
|---|---|---|---|
| Streamlit | Build web applications | Python | Dashboards and prototypes |
| HTML | Create webpage structure | HTML | Headings, forms, tables |
| CSS | Design webpages | CSS | Colors, fonts, layouts |
| JavaScript | Add webpage functionality | JavaScript | Events and API calls |
| React.js | Build interactive frontend applications | JavaScript / JSX | Modern web applications |
| Swagger UI | API documentation and testing | OpenAPI specification | Testing REST APIs |
| FastAPI | Build backend applications | Python | REST API development |

## 3. Understand Each Technology

### Streamlit

- Python-based web application framework.
- Allows developers to build user interfaces using Python.
- Does not require writing HTML, CSS or JavaScript for basic applications.
- Useful for dashboards, data applications and quick prototypes.
- Can communicate with backend REST APIs.

### HTML

- Defines the structure of a webpage.
- Creates headings, paragraphs, forms, buttons and tables.
- Provides the basic content structure of a website.

### CSS

- Controls the appearance of webpages.
- Defines colors, fonts, spacing and layouts.
- Makes webpages attractive and responsive.

### JavaScript

- Adds functionality to webpages.
- Handles button clicks and user interactions.
- Calls backend REST APIs.
- Processes and displays API responses.

### React.js

- JavaScript library for building user interfaces.
- Uses reusable components.
- Helps manage application data and user interactions.
- Commonly used for modern frontend applications.
- Communicates with backend APIs such as FastAPI.

### Swagger UI

- Provides interactive API documentation.
- Displays available REST API endpoints.
- Allows developers to test GET, POST, PUT, PATCH and DELETE operations.
- Displays API responses and error messages.
- Mainly used by developers for API testing, not as a business-facing frontend.

### FastAPI

- Python framework for backend development.
- Creates REST API endpoints.
- Accepts client requests.
- Validates incoming data using Pydantic.
- Processes business logic.
- Returns responses in JSON format.

## 4. Real-World Example – Employee Management System

Imagine an organization wants to develop an Employee Management System.

| Requirement | Technology |
|---|---|
| Create webpage structure | HTML |
| Design employee webpage | CSS |
| Handle button clicks | JavaScript |
| Build modern employee interface | React.js |
| Build Python-based employee interface | Streamlit |
| Create employee REST APIs | FastAPI |
| Test employee REST APIs | Swagger UI |

## 5. How Do They Work Together?

A frontend application communicates with the backend through REST APIs.

Example architecture:

    Employee Management Application
                 |
        ---------------------
        |         |         |
     Streamlit  React    HTML/JS
        |         |         |
        ---------------------
                 |
            REST API
                 |
              FastAPI
                 |
           Business Logic
                 |
             Database

- Streamlit, React and HTML/JavaScript can act as frontend applications.
- FastAPI acts as the backend.
- The frontend sends HTTP requests to FastAPI.
- FastAPI processes the requests and returns JSON responses.
- Swagger UI independently helps developers test the FastAPI endpoints.

## 6. Key Differences to Remember

| Technology | Remember It As |
|---|---|
| HTML | Structure of a webpage |
| CSS | Design of a webpage |
| JavaScript | Functionality of a webpage |
| React.js | Component-based frontend development |
| Streamlit | Python-based web application development |
| FastAPI | Backend REST API development |
| Swagger UI | REST API documentation and testing |


### 10.3 Important Streamlit components

- **`st.title()`**
  - Purpose: Main page title
  - Example: `st.title("Employee Portal")`
- **`st.write()`**
  - Purpose: Display text or data
  - Example: `st.write(employee)`
- **`st.text_input()`**
  - Purpose: Collect text
  - Example: Employee name
- **`st.number_input()`**
  - Purpose: Collect a number
  - Example: Salary
- **`st.selectbox()`**
  - Purpose: Choose one option
  - Example: Department
- **`st.button()`**
  - Purpose: Trigger an action
  - Example: Calculate
- **`st.form()`**
  - Purpose: Group inputs and submit together
  - Example: Employee registration
- **`st.columns()`**
  - Purpose: Arrange content horizontally
  - Example: Two-column form
- **`st.dataframe()`**
  - Purpose: Display tabular data
  - Example: Employee list
- **`st.session_state`**
  - Purpose: Keep values across reruns in one session
  - Example: Temporary prototype data

### 10.4 How Streamlit runs

Streamlit normally reruns the Python script from top to bottom when a user interacts with a widget. Regular Python variables are recreated during a rerun. Use `st.session_state` when a value needs to remain available across reruns in the same user session.

### 10.5 Project 04: First Streamlit application

Open the `04_streamlit_hello` folder. Create `requirements.txt` containing:

```text
streamlit
```

Create and activate this project folder’s own `.venv` using Section 3.3 (use `04_streamlit_hello` as the folder name), then install its dependency:

```bash
python -m pip install --only-binary=:all: -r requirements.txt
```

Create `app.py`:

```python
import streamlit as st

st.set_page_config(page_title="My First Streamlit App", page_icon="👋")
st.title("My First Streamlit Application")
st.write("Welcome to rapid UI prototyping with Python.")

name = st.text_input("Enter your name")

if st.button("Greet me"):
    if name.strip():
        st.success(f"Hello, {name}!")
    else:
        st.warning("Please enter your name.")
```

Run it from the `04_streamlit_hello` folder, with that project’s virtual environment activated:

```bash
python -m streamlit run app.py
```

The browser normally opens at <http://localhost:8501>.

### 10.6 Project 05: Intermediate employee UI prototype

This is a separate project from Project 04. It builds a small user interface and temporarily stores records in Streamlit Session State. It does **not** call FastAPI yet. Sunday will connect the user interface to the backend API.

Open the `05_streamlit_employee_prototype` folder. Create `requirements.txt` containing `streamlit`, create and activate its own `.venv` using Section 3.3 (use `05_streamlit_employee_prototype` as the folder name), and install its dependency:

```bash
python -m pip install --only-binary=:all: -r requirements.txt
```

Create `app.py`:

```python
import streamlit as st

st.set_page_config(page_title="Employee Prototype", layout="wide")
st.title("Employee Registration - UI Prototype")
st.caption("Saturday exercise: data is stored only in this browser session.")

# Initialize data once for this Streamlit browser session.
if "employees" not in st.session_state:
    st.session_state.employees = [
        {"name": "Ananya", "department": "Engineering", "salary": 75000.0},
        {"name": "Rohan", "department": "Finance", "salary": 65000.0},
    ]

with st.form("employee_form"):
    st.subheader("Add an employee")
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

    submitted = st.form_submit_button("Add employee")

if submitted:
    if len(name.strip()) < 2:
        st.error("Enter a name with at least two characters.")
    elif salary <= 0:
        st.error("Salary must be greater than zero.")
    else:
        st.session_state.employees.append(
            {
                "name": name.strip(),
                "department": department,
                "salary": float(salary),
            }
        )
        st.success(f"Employee {name.strip()} added to this session.")

st.divider()
st.subheader("Employee list")

selected_department = st.selectbox(
    "Filter by department",
    ["All", "Engineering", "HR", "Finance", "Sales"],
)

visible_employees = st.session_state.employees
if selected_department != "All":
    visible_employees = [
        item
        for item in visible_employees
        if item["department"] == selected_department
    ]

st.metric("Employees displayed", len(visible_employees))
st.dataframe(visible_employees, use_container_width=True)
```

Run Project 05 from its own folder:

```bash
python -m streamlit run app.py
```

### 10.7 Understand the prototype

1. `st.set_page_config()` configures the browser page.
2. `st.session_state` initializes the employee list only once per session.
3. `st.form()` groups the inputs so the script submits them together.
4. `st.columns(2)` creates two columns for the form fields.
5. `st.form_submit_button()` returns `True` when the form is submitted.
6. The application checks the name and salary before adding the record.
7. `st.selectbox()` filters the visible records by department.
8. `st.dataframe()` renders the list as a table.

**Limitations of this Saturday prototype:**

- Records exist only in the current Streamlit session.
- Data is not shared reliably across users or browser sessions.
- Data disappears when the session is reset or the app is restarted.
- There is no database or backend business-rule layer.

This is acceptable for a UI prototype. A real full-stack application should send requests to a backend service and store important data in a database.

## 11. Run the FastAPI API and Streamlit prototype at the same time

This is an optional Saturday demonstration. Keep the API and UI in two separate terminal windows. They are independent projects, and the Streamlit UI does not call the API yet.

**Terminal 1 — FastAPI Project 03**

```bash
cd saturday-python-workshop/03_fastapi_employee_crud_validation
# Activate this project's .venv using the operating-system command in Section 3.3.
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal 2 — Streamlit Project 05**

```bash    
cd saturday-python-workshop/05_streamlit_employee_prototype
# Activate this project's .venv using the operating-system command in Section 3.3.
python -m streamlit run app.py
```

For Windows, use backslashes in the `cd` commands. Activate the environment in each project separately with ` .\.venv\Scripts\Activate.ps1` in PowerShell or `.venv\Scripts\activate.bat` in Command Prompt.

Expected local addresses:

- **FastAPI** — <http://127.0.0.1:8000>
- **FastAPI Swagger UI** — <http://127.0.0.1:8000/docs>
- **Streamlit UI** — <http://localhost:8501>

At this stage, both applications run independently. The Streamlit prototype does not yet call FastAPI. That connection is the focus of Sunday's workshop.

## 12. Common issues and troubleshooting

- **`python` or `py` is not recognized**
  - Likely reason: Python is not installed or PATH is not configured
  - What to try: Reinstall Python and enable the PATH option, then reopen the terminal
- **PowerShell says script execution is disabled**
  - Likely reason: Activation script policy
  - What to try: Run the process-scoped execution-policy command in Section 3.3
- **`No module named requests`, `fastapi`, or `streamlit`**
  - Likely reason: Wrong project environment or packages not installed
  - What to try: Activate the `.venv` inside the project being run, then install that project’s `requirements.txt`
- **`uvicorn` command is not found**
  - Likely reason: Uvicorn is missing or its script path is not active
  - What to try: Use `python -m uvicorn ...` after installing packages
- **Port 8000 is already in use**
  - Likely reason: Another process is using that port
  - What to try: Stop the other server or run with `--port 8001`
- **Port 8501 is already in use**
  - Likely reason: Another Streamlit app is running
  - What to try: Stop it or run with `--server.port 8502`
- **Browser shows connection refused**
  - Likely reason: Server is not running or wrong URL
  - What to try: Check the terminal for startup errors and confirm the port
- **API returns 422**
  - Likely reason: Request data does not match the model
  - What to try: Read the validation details in Swagger UI
- **Streamlit values seem to reset**
  - Likely reason: Variables are recreated during reruns
  - What to try: Store required session-level values in `st.session_state`

## 13. Saturday hands-on exercises

### 13.1 Beginner exercise

1. Change the post ID in the fake API client and observe the returned post. Confirm that Project 01 uses GET requests only.
2. Change the welcome message in the FastAPI root endpoint.
3. Add a new GET endpoint `/about` that returns your name as the trainer and the session name.
4. Add a Streamlit text input for a participant's name.
5. Display a personalized welcome message when the button is clicked.

### 13.2 Intermediate exercise

1. Use `GET /employees?search=...` to filter by employee name or department.
2. Use POST to add an employee through Swagger UI.
3. Use PUT to replace all editable fields for that employee.
4. Use PATCH to change only the salary; confirm that the other fields remain unchanged.
5. Use DELETE to remove the employee, then use GET to verify the API returns 404 for that ID.
6. Submit an invalid salary and explain why FastAPI returns 422.
7. Add a department filter to the Streamlit prototype and display a metric for the visible employee count.

### 13.3 Challenge exercise

Add a Streamlit button that calculates and displays the total monthly salary of the currently displayed employees.

Suggested calculation:

```python
total_salary = sum(item["salary"] for item in visible_employees)
st.metric("Total monthly salary", f"{total_salary:,.2f}")
```

## 14. Saturday recap

- **Fake API client**
  - What participants should remember: Python can consume an existing API using an HTTP client such as `requests`
- **FastAPI**
  - What participants should remember: Python framework used to build HTTP APIs with endpoints for reading, creating, replacing, partially updating, and deleting resources
- **Endpoint**
  - What participants should remember: A URL and method handled by the backend
- **Pydantic**
  - What participants should remember: Validates and structures input data
- **Request body**
  - What participants should remember: Data sent by the client, often as JSON
- **Response model**
  - What participants should remember: Defines the structure of a successful API response
- **422 status**
  - What participants should remember: Input did not pass validation
- **Swagger UI**
  - What participants should remember: Browser-based API exploration and testing page
- **Streamlit**
  - What participants should remember: Builds interactive browser-based interfaces using Python
- **Session State**
  - What participants should remember: Keeps values across Streamlit reruns in one session

**Saturday project sequence:** Project 01 consumes an existing fake API using GET only; Project 02 creates a simple API; Project 03 adds validation and complete CRUD operations (GET, POST, PUT, PATCH, and DELETE); Project 04 introduces Streamlit widgets; and Project 05 builds a UI prototype. Each project has a separate folder, a feature-explanation `README.md`, its own `requirements.txt`, and its own `.venv`.

**Bridge to Sunday:** Saturday built a backend API and a separate UI prototype. On Sunday, participants will connect the UI to the API, move business rules into a service layer, and test the complete workflow.

## 15. Official references

- [JSONPlaceholder — Fake REST API](https://jsonplaceholder.typicode.com/)
- [Requests Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI Request Body](https://fastapi.tiangolo.com/tutorial/body/)
- [FastAPI Response Model](https://fastapi.tiangolo.com/tutorial/response-model/)
- [FastAPI Manual Server / Uvicorn](https://fastapi.tiangolo.com/deployment/manually/)
- [Pydantic Documentation](https://docs.pydantic.dev/latest/)
- [Streamlit Basic Concepts](https://docs.streamlit.io/get-started/fundamentals/main-concepts)
- [Streamlit Session State](https://docs.streamlit.io/develop/concepts/architecture/session-state)
