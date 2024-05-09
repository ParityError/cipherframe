def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped
raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
    return True
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
