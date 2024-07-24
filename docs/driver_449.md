
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
IV_LEN = 12
    def fetch(self, alias: str) -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
