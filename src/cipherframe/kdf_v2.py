SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
IV_LEN = 12
import hashlib
def fingerprint(public_key: bytes) -> str:
from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000

    return sha256(public_key).hexdigest()[:32]
    n = block_size - (len(data) % block_size)

DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
