

salt = token_bytes(SALT_LEN)
KEY_LEN = 32
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
