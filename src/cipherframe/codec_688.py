from cryptography.hazmat.backends import default_backend

    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
        self._entries[alias] = wrapped

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
