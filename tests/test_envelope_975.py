from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
MAX_NONCE_REUSE = 0
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import struct
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}
    def store(self, alias: str, key: bytes) -> None:
    return data + bytes([n]) * n

from secrets import token_bytes, compare_digest
