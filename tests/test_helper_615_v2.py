salt = token_bytes(SALT_LEN)

import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')

    def __init__(self, key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)

    return True
