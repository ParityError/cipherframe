


import struct
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_P = 1
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise ValueError('nonce reuse detected')

    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
    return compare_digest(a, b)
