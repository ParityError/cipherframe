from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def constant_time_eq(a: bytes, b: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_R = 8
