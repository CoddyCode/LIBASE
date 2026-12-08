class Book:
    """Book class with all its function"""

    def __init__(self, book_id, title, author, isbn, category, pub_year, tot_cpy, avail_cpy):
        self.book_id = book_id
        self.author = author
        self.title = title
        self.isbn = isbn
        self.category = category
        self.pub_year = pub_year
        self.tot_cpy = tot_cpy
        self.avail_cpy = avail_cpy


    def to_dict(self):
        """Convert object into dictionary"""
        dictionary = {
            "book_id": self.book_id,
            "author": self.author,
            "title": self.title,
            "isbn": self.isbn,
            "category": self.category,
            "pub_year": self.pub_year,
            "tot_cpy": self.tot_cpy,
            "avail_cpy": self.avail_cpy
        }
        return dictionary


    @classmethod
    def from_dict(cls, data):
        """Convert dictionary into object"""
        return cls(
            book_id=data['book_id'],
            author=data['author'],
            title=data['title'],
            isbn=data['isbn'],
            category=data['category'],
            pub_year=data['pub_year'],
            tot_cpy=data['tot_cpy'],
            avail_cpy=data['avail_cpy']
        )