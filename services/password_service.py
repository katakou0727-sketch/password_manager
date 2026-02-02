from utils.password_utils import generate_key, encrypt_text, decrypt_text
import bcrypt
import base64
import os
from cryptography.fernet import InvalidToken

#クリップボード操作用ライブラリ
import threading
import time
import pyperclip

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
        #セッションキーがあるか確認(ログイン済みかどうか)
        if not self.session_key:
            print("エラー: 認証が必要です。")
            return
        #password暗号化
        encrypted_password = encrypt_text(password, self.session_key)
        #情報を辞書化
        entry = {
            "service": service,
            "user_id": user_id,
            "password": encrypted_password
        }
        self.repository.add(entry)

    def list_passwords(self):
        if not self.session_key:
            return []
        
        data = self.repository.get_password()
        results = []
        #パスワードを復号化
        for item in data:
            try:
                decrypt_item = item.copy()
                decrypt_item['password'] = decrypt_text(item['password'], self.session_key)
                results.append(decrypt_item)
            except InvalidToken:
                decrypt_item['password'] = "[復号失敗: 鍵が違います]"
                results.append(decrypt_item)
        return results
            
    
    def search_passwords(self, keyword):
        results = self.repository.search(keyword)
        
        decrypted_results = []
        for item in results:
            try:
                decrypted_item = item.copy()
                decrypted_item['password'] = decrypt_text(item['password'], self.session_key)
                decrypted_results.append(decrypted_item)
            except InvalidToken:
                decrypted_item['password'] = "[復号失敗: 鍵が違います]"
                decrypted_results.append(decrypted_item)
        return decrypted_results
    
    #クリップボード操作
    def copy_to_clipboard(self, password, delay=30):
        pyperclip.copy(password)
        print(f" (パスワードをクリップボードにコピーしました。{delay}秒後にクリアされます)")

        def clear_task():
            time.sleep(delay)
            # 現在のクリップボードの中身が、コピーしたパスワードと同じ場合のみクリアする
            # (別のものをコピーしていた場合に勝手に消さないための配慮)
            if pyperclip.paste() == password:
                pyperclip.copy("")

        # バックグラウンドでタイマーを開始
        threading.Thread(target=clear_task, daemon=True).start()

    def logout(self):
        self.session_key = None
        print("ログアウトしました。")