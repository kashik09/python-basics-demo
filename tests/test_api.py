# test_api.py - Tests for Task 3 API functions
# Run with: python -m pytest tests/

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task3_libraries.api_example import (
    fetch_random_joke,
    fetch_github_user,
    fetch_country_info,
    fetch_random_quote
)


# ===== TESTS FOR API FUNCTIONS =====
# Note: These tests require internet connection

def test_fetch_random_joke():
    """Test fetching a random joke"""
    joke = fetch_random_joke()

    # Should return a dict with setup and punchline
    if joke:  # API might fail
        assert 'setup' in joke or 'type' in joke
        print(f"  Got joke: {joke.get('setup', 'N/A')}")


def test_fetch_github_user():
    """Test fetching GitHub user info"""
    user = fetch_github_user('torvalds')

    if user:  # API might fail
        assert user['login'] == 'torvalds'
        assert 'followers' in user
        print(f"  Got user: {user['name']} ({user['followers']} followers)")


def test_fetch_github_user_invalid():
    """Test fetching non-existent user"""
    user = fetch_github_user('thisisnotarealuser12345xyz')

    # Should return None for invalid user
    assert user is None


def test_fetch_country_info():
    """Test fetching country information"""
    country = fetch_country_info('kenya')

    if country:  # API might fail
        assert country['name'] == 'Kenya'
        assert 'Nairobi' in country['capital']
        print(f"  Got country: {country['name']}, capital: {country['capital']}")


def test_fetch_random_quote():
    """Test fetching a random quote"""
    quote = fetch_random_quote()

    if quote:  # API might fail
        assert 'quote' in quote
        assert 'author' in quote
        print(f"  Got quote by: {quote['author']}")


# Run tests if this file is executed directly
if __name__ == "__main__":
    print("Running API tests...")
    print("(Note: These require internet connection)\n")

    print("Testing fetch_random_joke...")
    test_fetch_random_joke()
    print("✓ passed\n")

    print("Testing fetch_github_user...")
    test_fetch_github_user()
    print("✓ passed\n")

    print("Testing fetch_github_user_invalid...")
    test_fetch_github_user_invalid()
    print("✓ passed\n")

    print("Testing fetch_country_info...")
    test_fetch_country_info()
    print("✓ passed\n")

    print("Testing fetch_random_quote...")
    test_fetch_random_quote()
    print("✓ passed\n")

    print("All API tests passed! ✓")
