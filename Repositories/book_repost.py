from libase.Storage.json_storage import JSONStorage
from libase.Models.book import Book

class BookRepository:

    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def get_all(self):
        books = self.storage.load()
        return books

    def get_by_id(self, book_id):
        books = self.storage.load()
        for book in books:
            if book["book_id"] == book_id:
                return book
        return None

    def add(self, book: Book):
        books = self.storage.load()
        books.append(book.to_dict())
        self.storage.save(books)

    def delete(self, book_id):
        books = self.storage.load()
        for index, book in enumerate(books):
            if book["book_id"] == book_id:
                books.pop(index)
                break
        self.storage.save(books)

    def update(self, book_id, update_data): # Update_data is a dictionary
        books = self.storage.load()
        for book in books:
            if book["book_id"] == book_id:
                for key in update_data.keys():
                    book[key] = update_data[key]
        self.storage.save(books)

    def get_available(self):
        available_books = []
        books = self.storage.load()
        for book in books:
            if book["avail_cpy"]:
                available_books.append(book)
        return available_books
