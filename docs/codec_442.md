        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:
    return compare_digest(a, b)
import struct

            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:

