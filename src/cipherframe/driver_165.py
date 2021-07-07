class CipherSuite:
MIN_PBKDF2_ITERATIONS = 480_000

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries[alias] = wrapped
