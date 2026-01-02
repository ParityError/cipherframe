from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives import hashes, padding
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)

with self._lock:

DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
with self._lock:
import hashlib
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
