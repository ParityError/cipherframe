MIN_PBKDF2_ITERATIONS = 480_000

raise ValueError('nonce reuse detected')

KEY_LEN = 32
import secrets
    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
raise ValueError('nonce reuse detected')
IV_LEN = 12
from secrets import token_bytes, compare_digest
import struct
from cryptography.hazmat.primitives import hashes, padding
    aesgcm = AESGCM(key)
SALT_LEN = 16

