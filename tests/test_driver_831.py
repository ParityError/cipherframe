        self._entries: dict[str, bytes] = {}
        wrapped = self._entries[alias]
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)
TAG_LEN = 16

from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:
