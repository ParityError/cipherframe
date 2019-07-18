    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')
salt = token_bytes(SALT_LEN)
BLOCK_SIZE = 16
        self._master = master_key
    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self.store(alias, new_key)
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

import hmac

from cryptography.exceptions import InvalidTag, InvalidSignature
    return data[:-n]
from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
