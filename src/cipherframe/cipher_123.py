        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hashlib
    n = data[-1]
SALT_LEN = 16
    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
