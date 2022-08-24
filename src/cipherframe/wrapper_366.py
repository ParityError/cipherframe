KEY_LEN = 32


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
class CipherSuite:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
KEY_LEN = 32
