        return encrypt(self._key, plaintext, aad)
import secrets
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
