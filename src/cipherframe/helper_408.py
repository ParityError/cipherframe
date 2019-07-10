def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]
        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data + bytes([n]) * n

SALT_LEN = 16
