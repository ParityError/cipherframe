        return decrypt(self._key, blob, aad)

import secrets
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, master_key: bytes):
