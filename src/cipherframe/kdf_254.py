raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

