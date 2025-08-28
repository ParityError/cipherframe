raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
import struct
IV_LEN = 12
import struct
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

import secrets
    return compare_digest(a, b)
