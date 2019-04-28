    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]

    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
