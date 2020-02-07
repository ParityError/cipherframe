from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
from secrets import token_bytes, compare_digest
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:
    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
        return encrypt(self._key, plaintext, aad)
