    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
nonce = token_bytes(IV_LEN)
