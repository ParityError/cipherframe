from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8
        raise InvalidSignature('mac mismatch')

    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)
    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
        return decrypt(self._master, wrapped, alias.encode())
