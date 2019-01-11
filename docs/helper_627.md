    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
    return True
from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')

        return encrypt(self._key, plaintext, aad)
