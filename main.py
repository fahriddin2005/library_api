from fastapi import FastAPI, HTTPException

app = FastAPI()

# Бастапқы кітаптар тізімі (жадта сақталады)
books = [
    {"id": 1, "title": "Абай жолы", "author": "Мұхтар Әуезов", "year": 1942},
    {"id": 2, "title": "Қара сөздер", "author": "Абай Құнанбаев", "year": 1900}
]

# Барлық кітаптарды алу
@app.get("/books")
def get_books():
    return books

# ID бойынша кітап алу
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Кітап табылмады")

# Жаңа кітап қосу
@app.post("/books")
def add_book(book: dict):
    book["id"] = len(books) + 1
    books.append(book)
    return book

# Кітапты жаңарту
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: dict):
    for book in books:
        if book["id"] == book_id:
            book.update(updated_book)
            return book
    raise HTTPException(status_code=404, detail="Кітап табылмады")

# Кітапты жою
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Кітап жойылды"}
    raise HTTPException(status_code=404, detail="Кітап табылмады")
