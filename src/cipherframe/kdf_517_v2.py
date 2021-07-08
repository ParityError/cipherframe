    if n == 0 or n > BLOCK_SIZE:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
