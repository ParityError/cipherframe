def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n

import struct

    n = block_size - (len(data) % block_size)

TAG_LEN = 16
