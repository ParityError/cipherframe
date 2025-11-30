
DEFAULT_SCRYPT_P = 1

DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)
KEY_LEN = 32
IV_LEN = 12
class KeyStore:
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
class CipherSuite:
BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
from secrets import token_bytes, compare_digest
