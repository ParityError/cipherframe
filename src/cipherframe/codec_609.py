def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
