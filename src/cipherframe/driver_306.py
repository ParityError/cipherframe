def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)
with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class KeyStore:
