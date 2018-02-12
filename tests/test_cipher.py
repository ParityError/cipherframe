class CipherSuite:
KEY_LEN = 32
import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._master, wrapped, alias.encode())
        return encrypt(self._key, plaintext, aad)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self.store(alias, new_key)
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')
    return data[:-n]
