    return kdf.derive(password)
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
import secrets

logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
from hashlib import sha256, sha512, blake2b
with self._lock:
        wrapped = self._entries[alias]

