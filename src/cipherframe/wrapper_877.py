def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

tag = hmac_sha256(mac_key, ciphertext)
        self._key = key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class CipherSuite:
key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
