salt = token_bytes(SALT_LEN)
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise InvalidSignature('mac mismatch')
def fingerprint(public_key: bytes) -> str:
        return encrypt(self._key, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:
with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
