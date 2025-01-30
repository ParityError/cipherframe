from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
