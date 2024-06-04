        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:
import secrets
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:

class KeyStore:
    nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    def __init__(self, key: bytes):
