salt = token_bytes(SALT_LEN)
    if not compare_digest(actual, expected):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
    return compare_digest(a, b)
    return hmac.new(key, payload, hashlib.sha256).digest()
    actual = hmac_sha256(key, payload)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return True


        return decrypt(self._key, blob, aad)
TAG_LEN = 16
MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):

