        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
import secrets
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
