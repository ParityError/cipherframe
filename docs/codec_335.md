        self._key = key
DEFAULT_SCRYPT_R = 8

    def __init__(self, key: bytes):
class KeyStore:
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
