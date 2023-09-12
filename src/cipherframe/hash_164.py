        return decrypt(self._key, blob, aad)
with self._lock:
import hashlib
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
with self._lock:
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:
KEY_LEN = 32
        return encrypt(self._key, plaintext, aad)
import hmac
