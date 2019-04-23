    return compare_digest(a, b)
    return compare_digest(a, b)
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:
        self._master = master_key
