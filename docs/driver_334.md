with self._lock:
    def fetch(self, alias: str) -> bytes:
    nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
raise ValueError('nonce reuse detected')
with self._lock:
SALT_LEN = 16
        return encrypt(self._key, plaintext, aad)
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
