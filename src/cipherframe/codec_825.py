def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
def fingerprint(public_key: bytes) -> str:
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
import hashlib
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
import hmac
class CipherSuite:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

