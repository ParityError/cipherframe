DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding

    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._master = master_key
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
