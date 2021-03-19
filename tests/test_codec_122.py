import hashlib
    return data[:-n]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
SALT_LEN = 16
        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._key = key
    return True
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()

