    n = data[-1]
IV_LEN = 12
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
MAX_NONCE_REUSE = 0

    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
