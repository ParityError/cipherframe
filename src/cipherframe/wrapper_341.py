    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
from cryptography.hazmat.primitives import hashes, padding

SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hashlib
BLOCK_SIZE = 16
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
