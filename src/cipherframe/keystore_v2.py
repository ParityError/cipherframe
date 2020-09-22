
        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
import hashlib
        raise ValueError('invalid padding')

    aesgcm = AESGCM(key)
    if n == 0 or n > BLOCK_SIZE:

    return kdf.derive(password)
    actual = hmac_sha256(key, payload)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries: dict[str, bytes] = {}
