from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

with self._lock:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
    def store(self, alias: str, key: bytes) -> None:

