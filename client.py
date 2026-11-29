import typer
import requests
import json
from urllib.parse import quote

app = typer.Typer()
API_URL = "http://127.0.0.1:8000"

@app.command()
def create_book(title: str, author: str, year: int):
    """Create a new book in the library."""
    response = requests.post(f"{API_URL}/books/", json={"title": title, "author": author, "year": year})
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def get_books(skip: int = 0, limit: int = 10):
    """Retrieve a page of books."""
    response = requests.get(f"{API_URL}/books/", params={"skip": skip, "limit": limit})
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def search_by_author(author: str):
    """Find books by author name (case-insensitive)."""
    encoded_author = quote(author, safe="")
    response = requests.get(f"{API_URL}/books/author/{encoded_author}")
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def search_by_year_range(start_year: int, end_year: int):
    """Find books published between two years, inclusive."""
    response = requests.get(f"{API_URL}/books/year/{start_year}/{end_year}")
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def get_book(book_id: int):
    """Retrieve a book by ID."""
    response = requests.get(f"{API_URL}/books/{book_id}")
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def update_book(book_id: int, title: str, author: str, year: int):
    """Update a book by ID."""
    response = requests.put(f"{API_URL}/books/{book_id}", json={"title": title, "author": author, "year": year})
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def delete_book(book_id: int):
    """Delete a book by ID."""
    response = requests.delete(f"{API_URL}/books/{book_id}")
    typer.echo(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    app()
