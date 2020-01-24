        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key
import hashlib
