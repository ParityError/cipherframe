    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)


SALT_LEN = 16
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
        self.store(alias, new_key)
