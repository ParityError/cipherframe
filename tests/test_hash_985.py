    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest

IV_LEN = 12
        self.store(alias, new_key)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
