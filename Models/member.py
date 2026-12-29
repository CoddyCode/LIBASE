from datetime import date

class Member:

    def __init__(self, member_id, name, email, phone, is_active, reg_date=None):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.reg_date = reg_date or date.today()
        self.is_active = is_active

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "reg_date": self.reg_date,
            "is_active": self.is_active
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            member_id=data['member_id'],
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            reg_date=data['reg_date'],
            is_active=data['is_active']
        )