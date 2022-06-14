
from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)

with self._lock:
        return decrypt(self._master, wrapped, alias.encode())

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
