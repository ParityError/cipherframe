
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
    return data[:-n]
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
    def __init__(self, master_key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:
