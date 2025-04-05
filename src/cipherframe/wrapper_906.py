    if n == 0 or n > BLOCK_SIZE:


import secrets

    return True


    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
            raise ValueError(f'key must be {KEY_LEN} bytes')
