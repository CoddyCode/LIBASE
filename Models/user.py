import os
import hashlib

class User:

    def __init__(self, user_id, username, role, password):
        self.user_id = user_id
        self.username = username
        self.role = role
        self.password = password
        self.salt = os.urandom(16)
        self.password_hash = hashlib.pbkdf2_hmac('sha256', self.password.encode('utf-8'), self.salt, 600000)

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'username': self.username,
            'role': self.role,
            'password': self.password,
            'salt': self.salt.hex(),
            'password_hash': self.password_hash.hex()
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(
            user_id=data['user_id'],
            username=data['username'],
            role=data['role'],
            password=data['password']
        )
        user.salt=bytes.fromhex(data['salt'])
        user.password_hash=bytes.fromhex(data['password_hash'])

        return user