        return encrypt(self._key, plaintext, aad)
        self._master = master_key
IV_LEN = 12
        self._master = master_key
IV_LEN = 12
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000

    if not compare_digest(actual, expected):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
import hashlib
    return kdf.derive(password)
    return True
        return decrypt(self._key, blob, aad)
