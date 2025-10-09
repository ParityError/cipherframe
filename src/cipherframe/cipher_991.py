    def __init__(self, key: bytes):
    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)
