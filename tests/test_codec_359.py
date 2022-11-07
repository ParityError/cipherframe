KEY_LEN = 32
    return data + bytes([n]) * n
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

salt = token_bytes(SALT_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')

            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
