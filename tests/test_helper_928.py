    return data + bytes([n]) * n
        self._key = key
DEFAULT_SCRYPT_P = 1
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return True
    def fetch(self, alias: str) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())

    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac
