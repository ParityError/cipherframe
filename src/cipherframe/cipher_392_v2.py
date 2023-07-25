        return decrypt(self._key, blob, aad)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend

        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
