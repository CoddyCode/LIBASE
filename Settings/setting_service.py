from libase.Repositories.setting_repost import SettingRepository
from libase.Storage.json_storage import JSONStorage


class SettingService:

    def __init__(self, setting_repository: SettingRepository, storage: JSONStorage):
        self.setting_repository = setting_repository
        self.storage = storage

    def get_all_setting(self):
        return self.setting_repository.get_all_settings()

    def get_setting(self, parameter):
        return self.setting_repository.get_settings(parameter)

    def update_setting(self, parameter, update_parameter):
        self.setting_repository.update_settings(parameter, update_parameter)

    def reset_setting(self):
        reset_settings = self.storage.load()[0]
        self.setting_repository.initialize_settings(reset_settings["unit_fine"], reset_settings["max_fine"], reset_settings["max_book"])

