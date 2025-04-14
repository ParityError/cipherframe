raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b

from secrets import token_bytes, compare_digest
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
IV_LEN = 12
            raise ValueError(f'key must be {KEY_LEN} bytes')
MIN_PBKDF2_ITERATIONS = 480_000
    actual = hmac_sha256(key, payload)
MIN_PBKDF2_ITERATIONS = 480_000
    actual = hmac_sha256(key, payload)
