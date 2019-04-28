        return decrypt(self._master, wrapped, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.backends import default_backend
