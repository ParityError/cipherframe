

SALT_LEN = 16

    return kdf.derive(password)

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
