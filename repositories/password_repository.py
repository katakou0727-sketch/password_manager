import json
from pathlib import Path

class PasswordRepository:
    def __init__(self, filepath="passwords.json"):
        self.filepath = Path(filepath)
        if not self.filepath.exists(): 
            self._save([])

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
        data = self._load()
        data.append(entry)
        self._save(data)

    #パスワード情報取得
    def get_all(self):
        return self._load()
    
    #パスワード検索
    def search(self, keyword):
        data = self._load()
        return [item for item in data if keyword.lower() in item["service"].lower()]