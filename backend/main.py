"""
FastAPI Backend for Python Tasks
Exposes math operations, external APIs, and chart generation as REST endpoints.
"""

import io
import base64
import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for server
import matplotlib.pyplot as plt

# Add parent directory to path to import existing modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from task1_functions.math_functions import math_operations, calculate_average, compare_numbers
from task2_modules.math_operations import add, subtract, multiply, divide, power

app = FastAPI(
    title="Python Tasks API",
    description="API for math operations, external data, and visualizations",
    version="1.0.0"
)

# Allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============ Request/Response Models ============

class CalculateRequest(BaseModel):
    a: float
    b: float
    power_exp: int = 2
    include_advanced: bool = False


class AverageRequest(BaseModel):
    numbers: list[float]
    precision: int = 2


class CompareRequest(BaseModel):
    a: float
    b: float


# ============ Math Endpoints (Task 1 & 2) ============

@app.post("/api/calculate")
def calculate(req: CalculateRequest):
    """Perform multiple math operations on two numbers."""
    try:
        result = math_operations(req.a, req.b, req.power_exp, req.include_advanced)
        return {"success": True, "result": result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/average")
def average(req: AverageRequest):
    """Calculate the average of a list of numbers."""
    if not req.numbers:
        raise HTTPException(status_code=400, detail="Numbers list cannot be empty")
    result = calculate_average(*req.numbers, precision=req.precision)
    return {"success": True, "result": result}


@app.post("/api/compare")
def compare(req: CompareRequest):
    """Compare two numbers."""
    result = compare_numbers(req.a, req.b)
    return {"success": True, "result": result}


# ============ External API Endpoints (Task 3) ============

@app.get("/api/joke")
def get_joke():
    """Fetch a random joke."""
    try:
        response = requests.get(
            "https://official-joke-api.appspot.com/random_joke",
            timeout=10
        )
        response.raise_for_status()
        return {"success": True, "data": response.json()}
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Failed to fetch joke: {str(e)}")


@app.get("/api/github/{username}")
def get_github_user(username: str):
    """Fetch GitHub user information."""
    try:
        response = requests.get(
            f"https://api.github.com/users/{username}",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        return {
            "success": True,
            "data": {
                "name": data.get("name"),
                "login": data.get("login"),
                "avatar_url": data.get("avatar_url"),
                "public_repos": data.get("public_repos"),
                "followers": data.get("followers"),
                "following": data.get("following"),
                "bio": data.get("bio"),
                "location": data.get("location"),
                "created_at": data.get("created_at", "")[:10],
            }
        }
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Failed to fetch user: {str(e)}")


@app.get("/api/github/{username}/repos")
def get_github_repos(username: str, limit: int = 10):
    """Fetch GitHub user's repositories sorted by stars."""
    try:
        response = requests.get(
            f"https://api.github.com/users/{username}/repos",
            params={"sort": "stars", "direction": "desc", "per_page": limit},
            timeout=10
        )
        response.raise_for_status()
        repos = response.json()
        return {
            "success": True,
            "data": [
                {"name": repo["name"], "stars": repo["stargazers_count"]}
                for repo in repos
            ]
        }
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Failed to fetch repos: {str(e)}")


@app.get("/api/country/{name}")
def get_country(name: str):
    """Fetch country information."""
    try:
        response = requests.get(
            f"https://restcountries.com/v3.1/name/{name}",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()[0]
        return {
            "success": True,
            "data": {
                "name": data.get("name", {}).get("common"),
                "official_name": data.get("name", {}).get("official"),
                "flag": data.get("flags", {}).get("svg"),
                "capital": data.get("capital", ["N/A"])[0],
                "population": data.get("population", 0),
                "region": data.get("region"),
                "subregion": data.get("subregion"),
                "languages": list(data.get("languages", {}).values()),
                "currencies": list(data.get("currencies", {}).keys()),
            }
        }
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Failed to fetch country: {str(e)}")


@app.get("/api/quote")
def get_quote():
    """Fetch a random inspirational quote."""
    try:
        response = requests.get("https://zenquotes.io/api/random", timeout=10)
        response.raise_for_status()
        data = response.json()[0]
        return {
            "success": True,
            "data": {
                "quote": data.get("q"),
                "author": data.get("a"),
            }
        }
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Failed to fetch quote: {str(e)}")


# ============ Chart Endpoints (Task 3) ============

def fig_to_base64(fig):
    """Convert matplotlib figure to base64 PNG."""
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    buf.close()
    plt.close(fig)
    return img_base64


@app.get("/api/chart/github-stars/{username}")
def chart_github_stars(username: str, limit: int = 8):
    """Generate a bar chart of GitHub repository stars."""
    try:
        response = requests.get(
            f"https://api.github.com/users/{username}/repos",
            params={"sort": "stars", "direction": "desc", "per_page": limit},
            timeout=10
        )
        response.raise_for_status()
        repos = response.json()

        if not repos:
            raise HTTPException(status_code=404, detail="No repositories found")

        names = [r["name"][:15] for r in repos]
        stars = [r["stargazers_count"] for r in repos]

        fig, ax = plt.subplots(figsize=(10, 6))
        colors = plt.cm.viridis([i/len(names) for i in range(len(names))])
        bars = ax.barh(names, stars, color=colors)

        for bar, star in zip(bars, stars):
            ax.text(bar.get_width() + max(stars)*0.01, bar.get_y() + bar.get_height()/2,
                    f'{star:,}', va='center', fontsize=9)

        ax.set_title(f'Top Repositories for {username}', fontsize=14, fontweight='bold')
        ax.set_xlabel('Stars')
        ax.invert_yaxis()
        fig.tight_layout()

        return {"success": True, "image": fig_to_base64(fig)}

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Failed to fetch repos: {str(e)}")


@app.get("/api/chart/population")
def chart_population():
    """Generate a bar chart of African country populations."""
    countries_data = []
    countries = ["kenya", "nigeria", "egypt", "south africa", "ethiopia"]

    for country in countries:
        try:
            response = requests.get(
                f"https://restcountries.com/v3.1/name/{country}",
                timeout=10
            )
            response.raise_for_status()
            data = response.json()[0]
            countries_data.append({
                "name": data["name"]["common"],
                "population": data["population"] / 1_000_000
            })
        except:
            continue

    if not countries_data:
        raise HTTPException(status_code=503, detail="Failed to fetch country data")

    names = [d["name"] for d in countries_data]
    populations = [d["population"] for d in countries_data]
    colors = ['#2ecc71', '#3498db', '#e74c3c', '#9b59b6', '#f39c12']

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(names, populations, color=colors[:len(names)], edgecolor='black')

    for bar, pop in zip(bars, populations):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f'{pop:.1f}M', ha='center', fontsize=10)

    ax.set_title('African Countries by Population', fontsize=14, fontweight='bold')
    ax.set_xlabel('Country')
    ax.set_ylabel('Population (millions)')
    fig.tight_layout()

    return {"success": True, "image": fig_to_base64(fig)}


@app.get("/api/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
