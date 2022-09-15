with self._lock:

from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
