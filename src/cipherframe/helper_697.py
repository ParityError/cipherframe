def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
SALT_LEN = 16
import secrets
    return data[:-n]



    return data[:-n]
    def fetch(self, alias: str) -> bytes:
with self._lock:
KEY_LEN = 32
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
