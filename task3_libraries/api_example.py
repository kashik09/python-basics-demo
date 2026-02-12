# Task 3: Libraries - Using the requests library
# Fetches data from a public API

import requests


def fetch_random_joke():
    """Fetch a random joke from a public API."""
    url = "https://official-joke-api.appspot.com/random_joke"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        joke = response.json()
        return joke
    except requests.exceptions.RequestException as e:
        print(f"Error fetching joke: {e}")
        return None


def fetch_github_user(username):
    """Fetch public GitHub user information."""
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        user_data = response.json()
        return {
            "name": user_data.get("name"),
            "login": user_data.get("login"),
            "public_repos": user_data.get("public_repos"),
            "followers": user_data.get("followers"),
            "bio": user_data.get("bio"),
        }
    except requests.exceptions.RequestException as e:
        print(f"Error fetching user: {e}")
        return None


if __name__ == "__main__":
    # Example 1: Fetch a random joke
    print("=== Random Joke ===")
    joke = fetch_random_joke()
    if joke:
        print(f"Setup: {joke['setup']}")
        print(f"Punchline: {joke['punchline']}")

    print()

    # Example 2: Fetch GitHub user info
    print("=== GitHub User Info ===")
    user = fetch_github_user("python")
    if user:
        for key, value in user.items():
            print(f"{key}: {value}")
