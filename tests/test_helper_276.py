from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
import secrets
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
