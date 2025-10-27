        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
import secrets
    return compare_digest(a, b)
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
