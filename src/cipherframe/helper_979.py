    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._master = master_key
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_P = 1
        self._key = key

    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
