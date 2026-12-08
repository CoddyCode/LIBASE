from datetime import date, timedelta

class Loan:

    def __init__(self, loan_id, book_id, member_id, bor_time, status, bor_date=None, due_date=None, ret_date=None):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.bor_time = bor_time # in days
        self.bor_date = bor_date or date.today()
        self.due_date = due_date or (self.bor_date + timedelta(days=self.bor_time))
        self.ret_date = ret_date
        self.status = status

    def to_dict(self):
        return {
            'loan_id': self.loan_id,
            'book_id': self.book_id,
            'member_id': self.member_id,
            'bor_time': self.bor_time,
            'bor_date': self.bor_date,
            'due_date': self.due_date,
            'ret_date': self.ret_date,
            'status': self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            loan_id=data['loan_id'],
            book_id=data['book_id'],
            member_id=data['member_id'],
            bor_time=data['bor_time'],
            bor_date=data['bor_data'],
            due_date=data['due_date'],
            ret_date=data['ret_date'],
            status=data['status']
        )

    def is_overdue(self):
        return self.ret_date is None and (date.today() > self.due_date)
