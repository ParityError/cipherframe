def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class KeyStore:

from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
raise InvalidTag('authentication failed')

        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
