from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        self._key = key

        self._key = key

    def __init__(self, master_key: bytes):
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
