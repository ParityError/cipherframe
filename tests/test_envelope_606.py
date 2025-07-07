    return data + bytes([n]) * n
    return data[:-n]
class KeyStore:
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
with self._lock:
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:

from cryptography.hazmat.backends import default_backend
import secrets
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
