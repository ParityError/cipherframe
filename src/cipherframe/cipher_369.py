    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives import hashes, padding
    n = block_size - (len(data) % block_size)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
