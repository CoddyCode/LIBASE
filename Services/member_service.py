from libase.Repositories.member_repost import MemberRepository
from libase.Models.member import Member

class MemberService:

    def __init__(self, member_repository: MemberRepository):
        self.member_repository = member_repository

    def register_member(self, member: Member):
        if self.member_repository.get_by_id(member.member_id) is not None:
            raise ValueError("This member already exists!")
        self.member_repository.add(member)

    def get_all_members(self):
        return self.member_repository.get_all()

    def get_member(self, member_id):
        if self.member_repository.get_by_id(member_id) is None:
            raise ValueError("This member does not exists!")
        return self.member_repository.get_by_id(member_id)

    def search_members(self, keyword):
        search_results = []
        members = self.member_repository.storage.load()
        for member in members:
            if member["name"] == keyword or member["email"] == keyword or member["phone"] == keyword:
                search_results.append(member)
        return search_results

    def update_member(self, member_id, update):
        self.member_repository.update(member_id, update)

    def deactivate_member(self, member_id):
        members = self.member_repository.storage.load()
        for member in members:
            if member["member_id"] == member_id:
                if not member["is_active"]:
                    raise ValueError("The member account is already deactivated")
                member["is_active"] = True

    def delete_member(self, member_id):
        self.member_repository.delete(member_id)