from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()



class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float

books = []

@app.get("/")
def check():
    return {"status": "Good Shivam sir!"}


@app.post("/books")
def add_book(book: Book):
    books.append(book)
    return book

@app.get("/books")
def get_books():
    return books


@app.get("/books/{book_id}")
def get_bookbyId(book_id: int):
    for book in books:
        if book_id == book.id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

@app.put("/books/{book_id}")
def update_boooks(update_book:Book,book_id:int):
    for book in books:
        if book_id == book.id:
            book.title = update_book.title
            book.author = update_book.author
            book.price = update_book.price
            return book

    raise HTTPException(
        status_code=404,
        detail="id not matched"
    )

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book.id == book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )
    



