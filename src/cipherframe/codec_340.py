def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())

raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):
with self._lock:

    return True
MIN_PBKDF2_ITERATIONS = 480_000
    return True
    def rotate(self, alias: str, new_key: bytes) -> None:
