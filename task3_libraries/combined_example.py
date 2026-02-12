# Task 3: Libraries - Combining requests and matplotlib
# Fetch data from API and visualize it

"""
This module demonstrates combining multiple libraries:
- 'requests' for fetching data from APIs
- 'matplotlib' for visualizing the fetched data

This is a common real-world pattern in data analysis.
"""

import requests
import matplotlib.pyplot as plt


def fetch_github_repos(username, limit=10):
    """
    Fetch public repositories for a GitHub user.

    Args:
        username: GitHub username
        limit: Maximum number of repos to fetch

    Returns:
        list of dicts with repo name and stars
    """
    url = f"https://api.github.com/users/{username}/repos"
    params = {"sort": "stars", "direction": "desc", "per_page": limit}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        repos = response.json()
        return [
            {"name": repo["name"][:20], "stars": repo["stargazers_count"]}
            for repo in repos
        ]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching repos: {e}")
        return None


def fetch_population_data():
    """
    Fetch population data for African countries.

    Returns:
        list of dicts with country name and population
    """
    countries = ["kenya", "nigeria", "egypt", "south africa", "ethiopia"]
    data = []

    for country in countries:
        url = f"https://restcountries.com/v3.1/name/{country}"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            info = response.json()[0]
            data.append({
                "name": info["name"]["common"],
                "population": info["population"] / 1_000_000
            })
        except requests.exceptions.RequestException:
            continue

    return data if data else None


def visualize_github_stars(repos, username):
    """Create a bar chart of GitHub repository stars."""
    if not repos:
        print("No data to visualize")
        return

    names = [r["name"] for r in repos]
    stars = [r["stars"] for r in repos]

    plt.figure(figsize=(12, 6))
    colors = plt.cm.viridis([i/len(names) for i in range(len(names))])
    bars = plt.barh(names, stars, color=colors)

    for bar, star in zip(bars, stars):
        plt.text(bar.get_width() + 10, bar.get_y() + bar.get_height()/2,
                 f'{star:,}', va='center', fontsize=9)

    plt.title(f'Top Repositories for {username}', fontsize=14, fontweight='bold')
    plt.xlabel('Stars')
    plt.ylabel('Repository')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('github_stars.png', dpi=100)
    print(f"  Saved: github_stars.png")
    plt.close()


def visualize_population(data):
    """Create a bar chart of country populations."""
    if not data:
        print("No data to visualize")
        return

    names = [d["name"] for d in data]
    populations = [d["population"] for d in data]
    colors = ['#2ecc71', '#3498db', '#e74c3c', '#9b59b6', '#f39c12']

    plt.figure(figsize=(10, 6))
    bars = plt.bar(names, populations, color=colors[:len(names)], edgecolor='black')

    for bar, pop in zip(bars, populations):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{pop:.1f}M', ha='center', fontsize=10)

    plt.title('African Countries by Population', fontsize=14, fontweight='bold')
    plt.xlabel('Country')
    plt.ylabel('Population (millions)')
    plt.tight_layout()
    plt.savefig('population_chart.png', dpi=100)
    print(f"  Saved: population_chart.png")
    plt.close()


if __name__ == "__main__":
    print("\n" + "=" * 55)
    print("TASK 3: Combining APIs + Visualization")
    print("=" * 55)

    # Example 1: GitHub Repository Stars
    print("\n1. Fetching GitHub data for 'python'...")
    repos = fetch_github_repos("python", limit=8)
    if repos:
        print(f"   Found {len(repos)} repositories")
        visualize_github_stars(repos, "python")
    else:
        print("   Could not fetch GitHub data")

    # Example 2: Country Population Data
    print("\n2. Fetching population data for African countries...")
    population = fetch_population_data()
    if population:
        print(f"   Found data for {len(population)} countries")
        visualize_population(population)
    else:
        print("   Could not fetch population data")

    print("\n" + "=" * 55)
    print("Combined API + Visualization Demo Complete!")
    print("=" * 55)
