        self.store(alias, new_key)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
TAG_LEN = 16
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
