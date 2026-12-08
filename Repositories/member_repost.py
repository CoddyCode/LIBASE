from libase.Storage.json_storage import JSONStorage
from libase.Models.member import Member

class MemberRepository:

    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def get_all(self):
        members = self.storage.load()
        return members

    def get_by_id(self, member_id):
        members = self.storage.load()
        for member in members:
            if member["member_id"] == member_id:
                return member
        return None

    def add(self, member: Member):
        members = self.storage.load()
        members.append(member.to_dict())
        self.storage.save(members)

    def delete(self, member_id):
        members = self.storage.load()
        for index, member in enumerate(members):
            if member["member_id"] == member_id:
                members.pop(index)
                break
        self.storage.save(members)

    def update(self, member_id, update_data): # Update_data is a dictionary
        members = self.storage.load()
        for member in members:
            if member["member_id"] == member_id:
                for key in update_data.keys():
                    member[key] = update_data[key]
        self.storage.save(members)

