MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
    return compare_digest(a, b)
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class KeyStore:
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
