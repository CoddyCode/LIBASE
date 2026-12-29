import unittest

from datetime import date, timedelta

from Models.book import Book
from Models.loan import Loan
from Models.member import Member
from Models.user import User

class BookTest(unittest.TestCase):
    def setUp(self):
        self.book = Book(1, "My Book", "shabbaz", "123E456", "Tech",
                         2019, 1, 1)
        self.data = {
            "book_id": 1,
            "author": "shabbaz",
            "title": "My Book",
            "isbn": "123E456",
            "category": "Tech",
            "pub_year": 2019,
            "tot_cpy": 1,
            "avail_cpy": 1
        }

    def test_to_dict(self):
        result = self.book.to_dict()
        expected = {
            "book_id": 1,
            "author": "shabbaz",
            "title": "My Book",
            "isbn": "123E456",
            "category": "Tech",
            "pub_year": 2019,
            "tot_cpy": 1,
            "avail_cpy": 1
        }
        self.assertEqual(expected, result)  # add assertion here

    def test_from_dict(self):
        result = Book.from_dict(self.data)
        self.assertIsInstance(result, Book)
        self.assertEqual(result.book_id, 1)
        self.assertEqual(result.author, "shabbaz")

class LoanTest(unittest.TestCase):
    def setUp(self):
        self.loan = Loan(1, 1, 1, 7, 1)
        self.data = {
            'loan_id': 1,
            'book_id': 1,
            'member_id': 1,
            'bor_time': 7,
            'bor_date': date(2026, 12, 29).isoformat(),
            'due_date': date(2027, 1, 5).isoformat(),
            'ret_date': None,
            'status': 1
        }

    def test_to_dict(self):
        result = self.loan.to_dict()
        expected = {
            'loan_id': 1,
            'book_id': 1,
            'member_id': 1,
            'bor_time': 7,
            'bor_date': date(2026, 12, 29).isoformat(),
            'due_date': date(2027, 1, 5).isoformat(),
            'ret_date': None,
            'status': 1
        }
        self.assertEqual(expected, result)

    def test_from_dict(self):
        result = Loan.from_dict(self.data)

        self.assertIsInstance(result, Loan)
        self.assertEqual(result.due_date, date(2027, 1, 5))

class MemberTest(unittest.TestCase):

    def setUp(self):
        self.member = Member(1, "shabbaz", "example@gmail.com",
                             "000-000-000", 1, reg_date=date.today())
        self.data = {
            "member_id": 1,
            "name": "shabbaz",
            "email": "example@gmail.com",
            "phone": "000-000-000",
            "reg_date": date(2026, 12, 29),
            "is_active": 1
        }

    def test_to_dict(self):
        result = self.member.to_dict()
        expected = {
            "member_id": 1,
            "name": "shabbaz",
            "email": "example@gmail.com",
            "phone": "000-000-000",
            "reg_date": date(2026, 12, 29),
            "is_active": 1
        }
        self.assertEqual(expected, result)

    def test_from_dict(self):
        member = Member.from_dict(self.data)
        self.assertIsInstance(member, Member)
        self.assertEqual(member.member_id, 1)

class UserTest(unittest.TestCase):

    def setUp(self):
        self.user = User(1, "coddycode", "admin",
                         "coddy123")
        self.data = {
            'user_id': 1,
            'username': "coddycode",
            'role': "admin",
            'password': "coddy123",
            'salt': self.user.salt.hex(),
            'password_hash': self.user.password_hash.hex()
        }

    def test_to_dict(self):
        result = self.user.to_dict()
        expected = {
            'user_id': 1,
            'username': "coddycode",
            'role': "admin",
            'password': "coddy123",
            'salt': self.user.salt.hex(),
            'password_hash': self.user.password_hash.hex()
        }
        self.assertEqual(expected, result)

    def test_from_dict(self):
        user = User.from_dict(self.data)
        self.assertIsInstance(user, User)


if __name__ == '__main__':
    unittest.main()
