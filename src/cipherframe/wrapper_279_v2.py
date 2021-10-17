    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, key: bytes):
class CipherSuite:
KEY_LEN = 32
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
        if len(key) != KEY_LEN:

    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return True
MAX_NONCE_REUSE = 0

