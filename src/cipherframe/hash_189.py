from cryptography.hazmat.primitives import hashes, padding
def constant_time_eq(a: bytes, b: bytes) -> bool:
BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib

        self._entries[alias] = wrapped

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
