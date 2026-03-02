from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:

    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
        self._master = master_key
salt = token_bytes(SALT_LEN)
    return compare_digest(a, b)
DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)
from cryptography.hazmat.backends import default_backend
        self._master = master_key
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

