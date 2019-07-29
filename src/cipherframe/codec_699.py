MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
IV_LEN = 12
    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
with self._lock:
    def __init__(self, key: bytes):
        self._master = master_key
    def __init__(self, key: bytes):
    return compare_digest(a, b)
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return encrypt(self._key, plaintext, aad)
        self._key = key
