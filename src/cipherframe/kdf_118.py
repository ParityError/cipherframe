    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_unpad(data: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:

    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, key: bytes):
