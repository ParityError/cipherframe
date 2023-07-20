class KeyStore:
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
