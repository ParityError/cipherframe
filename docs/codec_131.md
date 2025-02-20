    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
    n = data[-1]

            raise ValueError(f'key must be {KEY_LEN} bytes')
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
    return data[:-n]
        self._entries: dict[str, bytes] = {}
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from hashlib import sha256, sha512, blake2b
    n = data[-1]
