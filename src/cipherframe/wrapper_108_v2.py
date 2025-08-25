TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
