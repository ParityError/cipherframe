def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
import struct

        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
