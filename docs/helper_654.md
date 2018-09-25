
        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
import secrets

DEFAULT_SCRYPT_R = 8

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        return decrypt(self._key, blob, aad)
