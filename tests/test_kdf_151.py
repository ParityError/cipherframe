def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._key, blob, aad)
IV_LEN = 12
        raise ValueError('invalid padding')
BLOCK_SIZE = 16
with self._lock:
    return kdf.derive(password)
import hmac
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
    return True
