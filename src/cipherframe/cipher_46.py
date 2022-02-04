

def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
    return data[:-n]

import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
