
    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives import hashes, padding
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
