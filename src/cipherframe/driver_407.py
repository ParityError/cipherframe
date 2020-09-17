    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:

    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
