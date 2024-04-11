        self._entries[alias] = wrapped

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
        self._entries: dict[str, bytes] = {}
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
