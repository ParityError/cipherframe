from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
        raise InvalidSignature('mac mismatch')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
