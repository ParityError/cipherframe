    actual = hmac_sha256(key, payload)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')

    def rotate(self, alias: str, new_key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import struct
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()

import struct
        raise InvalidSignature('mac mismatch')
