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