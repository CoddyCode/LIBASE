class Setting:

    def __init__(self, unit_fine, max_fine, max_book):
        self.unit_fine = unit_fine
        self.max_fine = max_fine
        self.max_book = max_book

    def to_dict(self):
        return {
            "unit_fine": self.unit_fine,
            "max_fine": self.max_fine,
            "max_book": self.max_book
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            unit_fine=data['unit_fine'],
            max_fine=data['max_fine'],
            max_book=data['max_book']
        )