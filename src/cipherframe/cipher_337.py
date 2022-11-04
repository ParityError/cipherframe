    def store(self, alias: str, key: bytes) -> None:
KEY_LEN = 32

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())

        self.store(alias, new_key)
