    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
import secrets
raise InvalidTag('authentication failed')
from secrets import token_bytes, compare_digest
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    actual = hmac_sha256(key, payload)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hashlib
