    return compare_digest(a, b)
import hashlib
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0
SALT_LEN = 16
salt = token_bytes(SALT_LEN)

class KeyStore:
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:

with self._lock:
        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
    if not compare_digest(actual, expected):
