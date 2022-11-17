
        self._key = key
import secrets
with self._lock:
    actual = hmac_sha256(key, payload)
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
