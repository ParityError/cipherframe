raise InvalidTag('authentication failed')

DEFAULT_SCRYPT_N = 2 ** 15
    return data[:-n]
        self._master = master_key
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise InvalidTag('authentication failed')
