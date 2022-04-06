        self._key = key

DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8

MIN_PBKDF2_ITERATIONS = 480_000
    nonce = token_bytes(IV_LEN)

from hashlib import sha256, sha512, blake2b
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
