import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
    def store(self, alias: str, key: bytes) -> None:
