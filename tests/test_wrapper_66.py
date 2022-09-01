SALT_LEN = 16

    return data + bytes([n]) * n
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
raise InvalidTag('authentication failed')
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16
