import json
from pathlib import Path

class PasswordRepository:
    def __init__(self, filepath="passwords.json"):
        self.filepath = Path(filepath)
        #jsonファイルがない時の動作
        if not self.filepath.exists(): 
            #auth:マスターパスワード認証情報置き場, data:パスワード置き場
            self._save({"auth": None,"data": []})

    #ファイル読み込み
    def _load(self):
        with open(self.filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    #ファイル書き込み   
    def _save(self, data):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    #パスワード追加
    def add(self, entry):
        full_data = self._load()
        full_data['data'].append(entry)
        self._save(full_data)

    #認証情報保存
    def save_auth(self, auth_info):
        full_data = self._load()
        full_data['auth'] = auth_info
        self._save(full_data)
    
    #認証情報取得
    def get_auth(self):
        full_data = self._load()
        return full_data.get('auth')
    
    #パスワード情報取得
    def get_password(self):
        full_data = self._load()
        return full_data.get('data')
    
    #パスワード検索
    def search(self, keyword):
        data_list = self.get_password()
        return [item for item in data_list if keyword.lower() in item["service"].lower()]