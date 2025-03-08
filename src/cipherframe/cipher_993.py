DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
            raise ValueError(f'key must be {KEY_LEN} bytes')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
with self._lock:
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
import secrets
