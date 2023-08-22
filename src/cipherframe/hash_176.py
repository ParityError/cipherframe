        raise InvalidSignature('mac mismatch')

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, master_key: bytes):

salt = token_bytes(SALT_LEN)
    if n == 0 or n > BLOCK_SIZE:
