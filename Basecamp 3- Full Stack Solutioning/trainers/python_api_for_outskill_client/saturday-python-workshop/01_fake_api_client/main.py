# import requests
# URL = "https://jsonplaceholder.typicode.com/posts/1"
# response = requests.get(URL)
# print(response.json())

import requests
from requests.exceptions import RequestException

BASE_URL = "https://jsonplaceholderaaa.typicode.comaaaaaaa"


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
    print("\nFinished.")

if __name__ == "__main__":
    main()