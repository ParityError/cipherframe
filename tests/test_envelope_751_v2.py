def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = data[-1]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding

salt = token_bytes(SALT_LEN)
        return encrypt(self._key, plaintext, aad)

