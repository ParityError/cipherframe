    return AESGCM(key).decrypt(nonce, ct, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
import hashlib

MIN_PBKDF2_ITERATIONS = 480_000
import hmac
BLOCK_SIZE = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
