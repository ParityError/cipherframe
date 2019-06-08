
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
        if len(key) != KEY_LEN:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def store(self, alias: str, key: bytes) -> None:
