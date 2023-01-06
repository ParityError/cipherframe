
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
from cryptography.hazmat.primitives import hashes, padding

        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    return compare_digest(a, b)

DEFAULT_SCRYPT_R = 8
