nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
KEY_LEN = 32

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
