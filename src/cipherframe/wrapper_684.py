with self._lock:
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
import struct

    if n == 0 or n > BLOCK_SIZE:
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

