from datetime import date, timedelta
from typing import Optional

class Loan:

    def __init__(self, loan_id, book_id, member_id, bor_time, status):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.bor_time = bor_time # in days
        self.status = status
        self.bor_date = date.today()
        self.due_date = self.bor_date + timedelta(days=self.bor_time)
        self.ret_date: Optional[date] = None


    def to_dict(self):
        return {
            'loan_id': self.loan_id,
            'book_id': self.book_id,
            'member_id': self.member_id,
            'bor_time': self.bor_time,
            'bor_date': self.bor_date.isoformat(),
            'due_date': self.due_date.isoformat(),
            'ret_date': self.ret_date,
            'status': self.status
        }

    @classmethod
    def from_dict(cls, data):
        loan =  cls(
            loan_id=data['loan_id'],
            book_id=data['book_id'],
            member_id=data['member_id'],
            bor_time=data['bor_time'],
            status=data['status']
        )
        loan.bor_date=date.fromisoformat(data['bor_date'])
        loan.due_date=date.fromisoformat(data['due_date'])
        loan.ret_date=data['ret_date']

        return loan

    def is_overdue(self):
        return self.ret_date is None and (date.today() > self.due_date)
