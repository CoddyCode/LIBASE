from libase.Repositories.book_repost import BookRepository
from libase.Models.book import Book

class BookService:

    def __init__(self, book_repository: BookRepository):
        self.book_repository = book_repository

    def add_book(self, book: Book):
        if self.book_repository.get_by_id(book.book_id) is not None:
            raise ValueError("Book already exists!")
        self.book_repository.add(book)

    def get_all_books(self):
        return self.book_repository.get_all()

    def get_book(self, book_id):
        if self.book_repository.get_by_id(book_id) is None:
            raise ValueError("The book does not exists!")
        return self.book_repository.get_by_id(book_id)

    def search_book(self, keyword):
        search_results = []
        books = self.book_repository.storage.load()
        for book in books:
            if book["title"] == keyword or book["isbn"] == keyword or book["author"] == keyword:
                search_results.append(book)
        return search_results

    def update_book(self, book_id, update): # update is a dictionary
        self.book_repository.update(book_id, update)

    def delete_book(self, book_id):
        self.book_repository.delete(book_id)

    def get_available_books(self):
        return self.book_repository.get_available()
