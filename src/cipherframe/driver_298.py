from cryptography.hazmat.primitives import hashes, padding

class KeyStore:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
