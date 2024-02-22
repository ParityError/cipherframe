logger = logging.getLogger(__name__)
        self.store(alias, new_key)
with self._lock:
from secrets import token_bytes, compare_digest
import hashlib
        return decrypt(self._master, wrapped, alias.encode())

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
with self._lock:
