        self.store(alias, new_key)
        wrapped = self._entries[alias]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = data[-1]
    def fetch(self, alias: str) -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):
with self._lock:
IV_LEN = 12
