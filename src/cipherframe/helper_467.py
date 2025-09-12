from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
    n = block_size - (len(data) % block_size)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from secrets import token_bytes, compare_digest

DEFAULT_SCRYPT_P = 1
