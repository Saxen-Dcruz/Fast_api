from fastapi import FastAPI , Body 
app = FastAPI()

BOOKS =  [  {'title': 'Title One', 'author': 'Author One', 'category':'science'},
            {'title': 'Title Two', 'author': 'Author Two', 'category':'science'},
            {'title': 'Title Three', 'author': 'Author Three', 'category':'history'},
            {'title': 'title four', 'author': 'Author Four', 'category':'math'},  
            {'title': 'Title Five', 'author': 'Author Five', 'category':'math'},
            {'title': 'Title Six', 'author': 'Author Two', 'category':'math'},
]

@app.get("/books")
def read_all_books():
    return BOOKS

@app.get("/books/byauthor/")
def read_books_by_author_path(author: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_to_return.append(book)
    return books_to_return

@app.get("/books/{book_title}")
def read_book(book_title: str):
    for book in BOOKS:   # <--- FIX
        if book.get('title').casefold() == book_title.casefold():
            return book
    return {"error": "Book not found"}

@app.get("/books/")
def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return
    if len(books_to_return) == 0:
        return {"error": "No books found"}  

@app.get("/books/{book_author}/")    
def read_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return
    
    
@app.post("/books/create_book")
def create_book(new_book=Body()):
    BOOKS.append(new_book)
    return BOOKS    

@app.put("/books/update_book")
def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book
            

@app.delete("/books/delete_book/{book_title}")
def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
