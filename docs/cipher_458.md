MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
    return AESGCM(key).decrypt(nonce, ct, aad)

    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32

    n = data[-1]
import struct

