    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')

        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_P = 1
class KeyStore:
    aesgcm = AESGCM(key)
from secrets import token_bytes, compare_digest
    return True
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
