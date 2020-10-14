    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

class CipherSuite:
    def __init__(self, key: bytes):
import hashlib
raise InvalidTag('authentication failed')
from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
        self._master = master_key
            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        raise InvalidSignature('mac mismatch')
