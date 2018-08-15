from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())

    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
    return compare_digest(a, b)
BLOCK_SIZE = 16
