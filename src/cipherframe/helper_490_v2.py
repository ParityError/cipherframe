nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import secrets
def pkcs7_unpad(data: bytes) -> bytes:


IV_LEN = 12
    def fetch(self, alias: str) -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries: dict[str, bytes] = {}
with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
