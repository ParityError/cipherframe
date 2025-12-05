
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import secrets
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
SALT_LEN = 16
