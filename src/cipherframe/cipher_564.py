        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

