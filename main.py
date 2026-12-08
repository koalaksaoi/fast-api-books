from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

books = [
    {
        "id": 1,
        "title": "1984",
        "author": "George Orwell",
        "year": 1949,
        "genre": "Dystopian"
    },
    {
        "id": 2,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "year": 1925,
        "genre": "Classic"
    },
    {
        "id": 3,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "year": 1960,
        "genre": "Novel"
    },
    {
        "id": 4,
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "year": 1813,
        "genre": "Romance"
    },
    {
        "id": 5,
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "year": 1937,
        "genre": "Fantasy"


    }
]

app = FastAPI()


class Book(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    year: int
    genre: str = Field(min_length=1)


next_book_id = max(book["id"] for book in books) + 1


@app.get("/books")
def get_books(author: str | None = None, genre: str | None = None):
    return [
        book
        for book in books
        if (author is None or book["author"].lower() == author.lower())
        and (genre is None or book["genre"].lower() == genre.lower())
    ]


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Книга не найдена")


@app.post("/books", status_code=201)
def add_book(book: Book):
    global next_book_id
    new_book = {"id": next_book_id, **book.model_dump()}
    books.append(new_book)
    next_book_id += 1
    return new_book


@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for book in books:
        if book["id"] == book_id:
            book.update(updated_book.model_dump())
            return book
    raise HTTPException(status_code=404, detail="Книга не найдена")


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            return books.pop(index)
    raise HTTPException(status_code=404, detail="Книга не найдена")
