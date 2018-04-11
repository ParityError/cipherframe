class KeyStore:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:

def constant_time_eq(a: bytes, b: bytes) -> bool:


salt = token_bytes(SALT_LEN)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
