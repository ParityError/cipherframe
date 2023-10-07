    return data[:-n]
    return compare_digest(a, b)
        self._key = key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b

    def store(self, alias: str, key: bytes) -> None:
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')
