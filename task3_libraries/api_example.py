# Task 3: Libraries - Using the requests library
# Fetches data from public APIs

"""
This module demonstrates how to use the 'requests' library to:
- Make HTTP GET requests to public APIs
- Handle JSON responses
- Implement error handling for network operations

Install: pip install requests
"""

import requests


def fetch_random_joke():
    """Fetch a random joke from a public API."""
    url = "https://official-joke-api.appspot.com/random_joke"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching joke: {e}")
        return None


def fetch_github_user(username):
    """
    Fetch public GitHub user information.

    Args:
        username: GitHub username to look up

    Returns:
        dict with user info or None if error
    """
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        return {
            "name": data.get("name"),
            "login": data.get("login"),
            "public_repos": data.get("public_repos"),
            "followers": data.get("followers"),
            "following": data.get("following"),
            "bio": data.get("bio"),
            "location": data.get("location"),
            "created_at": data.get("created_at", "")[:10],
        }
    except requests.exceptions.RequestException as e:
        print(f"Error fetching user: {e}")
        return None


def fetch_country_info(country_name):
    """
    Fetch country information from REST Countries API.

    Args:
        country_name: Name of the country to look up

    Returns:
        dict with country info or None if error
    """
    url = f"https://restcountries.com/v3.1/name/{country_name}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()[0]
        return {
            "name": data.get("name", {}).get("common"),
            "official_name": data.get("name", {}).get("official"),
            "capital": data.get("capital", ["N/A"])[0],
            "population": f"{data.get('population', 0):,}",
            "region": data.get("region"),
            "subregion": data.get("subregion"),
            "languages": list(data.get("languages", {}).values()),
            "currencies": list(data.get("currencies", {}).keys()),
        }
    except requests.exceptions.RequestException as e:
        print(f"Error fetching country: {e}")
        return None


def fetch_random_quote():
    """Fetch a random inspirational quote from ZenQuotes API."""
    url = "https://zenquotes.io/api/random"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()[0]
        return {
            "quote": data.get("q"),
            "author": data.get("a"),
        }
    except requests.exceptions.RequestException as e:
        print(f"Error fetching quote: {e}")
        return None


def print_dict(title, data):
    """Helper function to print dictionary data nicely."""
    print(f"\n{'=' * 50}")
    print(f"{title}")
    print('=' * 50)
    if data:
        for key, value in data.items():
            if isinstance(value, list):
                value = ", ".join(str(v) for v in value)
            print(f"  {key}: {value}")
    else:
        print("  No data available")


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("TASK 3: Using the 'requests' Library")
    print("=" * 50)

    # Example 1: Random Joke
    joke = fetch_random_joke()
    print_dict("Random Joke", joke)

    # Example 2: GitHub User Info
    user = fetch_github_user("torvalds")
    print_dict("GitHub User: torvalds", user)

    # Example 3: Country Information
    country = fetch_country_info("kenya")
    print_dict("Country: Kenya", country)

    # Example 4: Random Quote
    quote = fetch_random_quote()
    print_dict("Inspirational Quote", quote)

    print("\n" + "=" * 50)
    print("API Demo Complete!")
    print("=" * 50)
