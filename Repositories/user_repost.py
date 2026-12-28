import hashlib
import os
import hmac

from Storage.json_storage import JSONStorage
from Models.user import User

class UserRepository:

    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def get_all(self):
        users = self.storage.load()
        return users

    def get_by_username(self, username):
        users = self.storage.load()
        for user in users:
            if user["username"] == username:
                return user
        return None

    def get_by_id(self, user_id):
        users = self.storage.load()
        for user in users:
            if user["user_id"] == user_id:
                return user
        return None

    def add(self, user: User):
        users = self.storage.load()
        users.append(user.to_dict())
        self.storage.save(users)

    def update(self, user_id, update_data):
        users = self.storage.load()
        for user in users:
            if user["user_id"] == user_id:
                for key in update_data.keys():
                    user[key] = update_data[key]
        self.storage.save(users)

    def delete(self, user_id):
        users = self.storage.load()
        for index, user in enumerate(users):
            if user["user_id"] == user_id:
                users.pop(index)
        self.storage.save(users)

    def password_hash(self, password):
        salt = os.urandom(16)
        password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 600000)
        return salt, password_hash

    def verify_password(self, password, salt, stored_hash):
        new_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 600000)
        return hmac.compare_digest(new_hash, stored_hash)