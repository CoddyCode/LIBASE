from libase.Storage.json_storage import JSONStorage
from libase.Models.loan import Loan

class LoanRepository:

    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def get_all(self):
        loans = self.storage.load()
        return loans

    def get_by_id(self, loan_id):
        loans = self.storage.load()
        for loan in loans:
            if loan["loan_id"] == loan_id:
                return loan
        return None

    def add(self, loan: Loan):
        loans = self.storage.load()
        loans.append(loan.to_dict())
        self.storage.save(loans)

    def update(self, loan_id, update_data):
        loans = self.storage.load()
        for loan in loans:
            if loan["loan_id"] == loan_id:
                for key in update_data.keys():
                    loan[key] = update_data[key]
        self.storage.save(loans)
