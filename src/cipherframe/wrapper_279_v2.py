def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]
        raise ValueError('invalid padding')
MAX_NONCE_REUSE = 0
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
