    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
