    return sha256(public_key).hexdigest()[:32]
from hashlib import sha256, sha512, blake2b
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return compare_digest(a, b)
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
IV_LEN = 12
class KeyStore:
    def rotate(self, alias: str, new_key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
