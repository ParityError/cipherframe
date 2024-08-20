BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise InvalidTag('authentication failed')

    n = block_size - (len(data) % block_size)
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import struct
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
