import base64
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

#パスワードを鍵に変換
def generate_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

#暗号化
def encrypt_text(text: str, key: bytes) -> str:
    f = Fernet(key)
    return f.encrypt(text.encode()).decode()

#復号
def decrypt_text(encrypted_text: str, key: bytes) -> str:
    try:
        f = Fernet(key)
        return f.decrypt(encrypted_text.encode()).decode()
    except InvalidToken:
        return "[復号失敗: 鍵が正しくありません]"