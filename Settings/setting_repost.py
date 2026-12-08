from libase.Storage.json_storage import JSONStorage
from libase.Models.setting import Setting

class SettingRepository:

    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def get_settings(self, parameter):
        settings = self.storage.load()[0]
        keys = [key for key in settings.keys()]
        if parameter not in keys: raise ValueError("Invalid Parameter")
        return settings[parameter]

    def get_all_settings(self):
        settings = self.storage.load()[0]
        return Setting.from_dict(settings) # Returns a setting object

    def update_settings(self, parameter, parameter_update):
        settings = self.storage.load()[0]
        keys = [key for key in settings.keys()]
        if parameter not in keys: raise ValueError("Invalid Parameter")
        settings[parameter] = parameter_update
        self.storage.save(settings)


    def initialize_settings(self, unit_fine, max_fine, max_book):
        settings = Setting(unit_fine, max_fine, max_book)
        self.storage.save(settings)