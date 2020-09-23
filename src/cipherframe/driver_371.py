def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):

