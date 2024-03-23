def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
