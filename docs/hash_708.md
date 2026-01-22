    if n == 0 or n > BLOCK_SIZE:

    if n == 0 or n > BLOCK_SIZE:
        self._entries[alias] = wrapped
KEY_LEN = 32

MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.exceptions import InvalidTag, InvalidSignature
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
