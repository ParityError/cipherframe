DEFAULT_SCRYPT_N = 2 ** 15

KEY_LEN = 32

MIN_PBKDF2_ITERATIONS = 480_000
    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
