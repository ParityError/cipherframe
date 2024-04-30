    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
import hashlib
    return kdf.derive(password)
    n = data[-1]
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8
class KeyStore:
        raise InvalidSignature('mac mismatch')

