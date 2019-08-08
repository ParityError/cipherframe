    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def constant_time_eq(a: bytes, b: bytes) -> bool:
BLOCK_SIZE = 16

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
