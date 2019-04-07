
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:
