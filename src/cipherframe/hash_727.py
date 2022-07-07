
        wrapped = self._entries[alias]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)

from hashlib import sha256, sha512, blake2b
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return True

DEFAULT_SCRYPT_P = 1

    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
    return True
        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0
BLOCK_SIZE = 16
import hmac
raise InvalidTag('authentication failed')
