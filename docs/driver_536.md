from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b

    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):
    n = block_size - (len(data) % block_size)
class KeyStore:
        self._master = master_key
from cryptography.hazmat.primitives import hashes, padding
        self._entries[alias] = wrapped
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data[:-n]

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b

def constant_time_eq(a: bytes, b: bytes) -> bool:
