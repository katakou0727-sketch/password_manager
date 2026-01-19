from utils.password_utils import generate_key, encrypt_text, decrypt_text
import bcrypt
import base64
import os

class PasswordService:
    def __init__(self, repository):
        self.repository = repository
        self.session_key = None

    def register(self, master_password):
        auth_hash = bcrypt.hashpw(master_password.encode(), bcrypt.gensalt())
        key_salt = os.urandom(16)

        auth_info = {
            "hash": auth_hash.decode('utf-8'),
            "salt": base64.b64encode(key_salt).decode('utf-8')
        }

        self.repository.save_auth(auth_info)
        print("マスターパスワードの登録が完了しました！")

    def authenticate(self, password):
        #認証情報取得
        auth_info = self.repository.get_auth()
        if not auth_info:
            return False
        #パスワード照合
        if bcrypt.checkpw(password.encode(), auth_info['hash'].encode()):
            # 照合できたら、保存してあるソルトを使って「鍵」を生成
            salt = base64.b64decode(auth_info['salt'])
            self.session_key = generate_key(password, salt)
            return True
        return False

    def add_password(self, service, user_id, password):
        entry = {
            "service": service,
            "user_id": user_id,
            "password": password
        }
        self.repository.add(entry)

    def list_passwords(self):
        return self.repository.get_password()
    
    def search_passwords(self, keyword):
        return self.repository.repository.search(keyword)