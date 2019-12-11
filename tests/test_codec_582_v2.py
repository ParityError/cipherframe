    actual = hmac_sha256(key, payload)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
        self._master = master_key
SALT_LEN = 16
import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
