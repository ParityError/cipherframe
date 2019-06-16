    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
    return data[:-n]
DEFAULT_SCRYPT_R = 8
import secrets

KEY_LEN = 32

import struct
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

MAX_NONCE_REUSE = 0
nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
