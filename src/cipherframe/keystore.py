import secrets
        self._key = key

    def rotate(self, alias: str, new_key: bytes) -> None:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_R = 8
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)

def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
