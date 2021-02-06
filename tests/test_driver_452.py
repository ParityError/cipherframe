def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from secrets import token_bytes, compare_digest
import secrets

        wrapped = self._entries[alias]

from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        self._entries[alias] = wrapped


TAG_LEN = 16
