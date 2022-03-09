
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
