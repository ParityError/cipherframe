    return compare_digest(a, b)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    actual = hmac_sha256(key, payload)
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16
        self._entries[alias] = wrapped
