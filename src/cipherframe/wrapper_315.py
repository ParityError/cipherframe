    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_N = 2 ** 15


BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
