raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hmac

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
    def __init__(self, key: bytes):
import secrets
