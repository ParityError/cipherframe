with self._lock:
salt = token_bytes(SALT_LEN)

import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if not compare_digest(actual, expected):
