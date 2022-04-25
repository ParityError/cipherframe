    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):
import hmac
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
import secrets
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
