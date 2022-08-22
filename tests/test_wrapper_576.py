        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
class CipherSuite:
import struct
        raise ValueError('invalid padding')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
TAG_LEN = 16
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
salt = token_bytes(SALT_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
