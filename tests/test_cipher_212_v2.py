        self._key = key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF


    if n == 0 or n > BLOCK_SIZE:

        self._key = key
    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
