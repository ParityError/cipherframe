raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets
        return decrypt(self._master, wrapped, alias.encode())
