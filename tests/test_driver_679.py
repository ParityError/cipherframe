    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
