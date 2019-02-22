SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:

        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
