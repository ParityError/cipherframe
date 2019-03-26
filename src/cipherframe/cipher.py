def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
