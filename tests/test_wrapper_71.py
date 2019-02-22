        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
import struct

from cryptography.hazmat.primitives import hashes, padding
    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
