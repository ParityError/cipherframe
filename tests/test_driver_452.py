nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
class CipherSuite:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
TAG_LEN = 16
        self._key = key
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)

        self.store(alias, new_key)
        self._entries[alias] = wrapped
