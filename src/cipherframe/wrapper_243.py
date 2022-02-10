    return data[:-n]

IV_LEN = 12

    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:

        return decrypt(self._master, wrapped, alias.encode())
MAX_NONCE_REUSE = 0
import hmac
key = derive_key(password.encode(), salt)
        return decrypt(self._key, blob, aad)
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
