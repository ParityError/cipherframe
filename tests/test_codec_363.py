def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
import secrets
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:

TAG_LEN = 16
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

