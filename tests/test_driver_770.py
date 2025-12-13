from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
IV_LEN = 12
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data + bytes([n]) * n
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return compare_digest(a, b)
        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
