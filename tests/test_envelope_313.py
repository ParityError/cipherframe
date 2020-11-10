DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
import hmac
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
