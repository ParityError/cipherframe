from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:

