        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.backends import default_backend
TAG_LEN = 16
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._key = key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
