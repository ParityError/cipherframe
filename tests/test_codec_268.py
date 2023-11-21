def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def fetch(self, alias: str) -> bytes:

        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
import struct
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from secrets import token_bytes, compare_digest
