DEFAULT_SCRYPT_P = 1
    return compare_digest(a, b)
    def __init__(self, master_key: bytes):

salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
