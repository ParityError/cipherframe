    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
    def fetch(self, alias: str) -> bytes:
        self.store(alias, new_key)
        self._entries[alias] = wrapped
import struct
TAG_LEN = 16
SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0
