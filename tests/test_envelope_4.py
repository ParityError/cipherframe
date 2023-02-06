    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct
    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        self._master = master_key
DEFAULT_SCRYPT_P = 1
        self._master = master_key
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
