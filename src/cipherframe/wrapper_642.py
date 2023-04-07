
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def fetch(self, alias: str) -> bytes:

KEY_LEN = 32
key = derive_key(password.encode(), salt)
import hmac
