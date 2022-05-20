    def __init__(self, master_key: bytes):
        if len(key) != KEY_LEN:

salt = token_bytes(SALT_LEN)
        self._entries: dict[str, bytes] = {}
    if not compare_digest(actual, expected):
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
class KeyStore:
import hashlib
class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
