from libase.Repositories.loan_repost import LoanRepository
from libase.Models.loan import Loan
from libase.Repositories.book_repost import BookRepository
from libase.Repositories.member_repost import MemberRepository
from datetime import date, timedelta
import uuid
from libase.Services.setting_service import SettingService

class LoanService:

    def __init__(self, loan_repository: LoanRepository, book_repostory: BookRepository, member_repository: MemberRepository, setting_service: SettingService):
        self.loan_repository = loan_repository
        self.book_repository = book_repostory
        self.member_repository = member_repository
        self.setting_service = setting_service


    def borrow_book(self, member_id, book_id, loan_period):
        if (self.member_repository.get_by_id(member_id) is not None) or (self.book_repository.get_by_id(book_id) is not None and (self.book_repository.get_by_id(book_id) in self.book_repository.get_available())):
            l_id = str(uuid.uuid4())
            bor_date = date.today()
            due_date = bor_date + timedelta(days=loan_period)
            ret_date = None
            loan = Loan(l_id, book_id, member_id, loan_period, True, bor_date, due_date, ret_date)
            self.loan_repository.add(loan)

            # Making the borrowed book unavailable
            book = self.book_repository.get_by_id(book_id)
            book["avail_cpy"] = False
            self.book_repository.storage.save(book)
        else: raise ValueError("We encountered an error creating the loan")

    def return_book(self, loan_id):
        if self.loan_repository.get_by_id(loan_id) is not None:
            loan = self.loan_repository.get_by_id(loan_id)
            if loan['ret_date'] is not None:
                raise ValueError("We encountered an error")
            loan['ret_date'] = date.today()
            loan['status'] = False

            # Making the returned book available
            book = self.book_repository.get_by_id(loan['book_id'])
            book['avail_cpy'] = True
            self.book_repository.storage.save(book)
        else: raise ValueError("There is an error returning the book")

    def get_member_loans(self, member_id):
        member_loans = []
        loans = self.loan_repository.get_all()
        if self.member_repository.get_by_id(member_id) is None:
            raise ValueError("The memberID is invalid")
        for loan in loans:
            if loan["member_id"] == member_id:
                member_loans.append(loan)
        return member_loans

    def get_active_loans(self):
        active_loans = []
        loans = self.loan_repository.get_all()
        for loan in loans:
            if loan["ret_date"] is None and loan["bor_date"] is not None:
                active_loans.append(loan)
        return active_loans

    def get_overdue_loans(self):
        overdue_loans = []
        loans = self.loan_repository.get_all()
        for loan in loans:
            if Loan.from_dict(loan).is_overdue():
                overdue_loans.append(loan)
        return overdue_loans

    def calculate_fine(self, loan_id):
        if self.loan_repository.get_by_id(loan_id) is None: raise ValueError("Invalid Loan ID!")
        loan = Loan.from_dict(self.loan_repository.get_by_id(loan_id))
        if not loan.is_overdue():
            return 0
        overdue_days = (loan.ret_date - loan.due_date).days # Returns an integer
        fine = overdue_days * self.setting_service.get_setting("unit_fine")
        if fine > self.setting_service.get_setting("max_fine"): return self.setting_service.get_setting("max_fine")
        return fine

