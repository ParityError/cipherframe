from cryptography.hazmat.backends import default_backend
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct
    def store(self, alias: str, key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
raise InvalidTag('authentication failed')
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature

        return decrypt(self._master, wrapped, alias.encode())
import hashlib
