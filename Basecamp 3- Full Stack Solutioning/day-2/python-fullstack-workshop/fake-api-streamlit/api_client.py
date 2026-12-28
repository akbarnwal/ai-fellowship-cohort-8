import requests

BASE_URL = "https://dummyjson.com"
TIMEOUT_SECONDS = 10


def get_users(limit: int = 30) -> list[dict]:
    """Fetch users from the DummyJSON fake REST API."""
    response = requests.get(
        url = f"{BASE_URL}/users",
        params={"limit": limit},
        timeout=TIMEOUT_SECONDS,
    )   
    response.raise_for_status()   
    payload = response.json()
    return payload.get("users", [])



def get_products(limit: int = 30) -> list[dict]:
    """Fetch products from the DummyJSON fake REST API."""
    response = requests.get(
        url = f"{BASE_URL}/products",
        params={"limit": limit},
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    payload = response.json()
    return payload.get("products", [])