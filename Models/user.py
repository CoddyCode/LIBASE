class User:

    def __init__(self, user_id, username, role, password):
        self.user_id = user_id
        self.username = username
        self.role = role
        self.password = password

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'username': self.username,
            'role': self.role,
            'password': self.password
        }

    @classmethod
    def from_method(cls, data):
        return cls(
            user_id=data['user_id'],
            username=data['username'],
            role=data['role'],
            password=data['password']
        )