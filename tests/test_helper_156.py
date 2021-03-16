        self._entries[alias] = wrapped
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries[alias] = wrapped
import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return AESGCM(key).decrypt(nonce, ct, aad)

        return encrypt(self._key, plaintext, aad)
