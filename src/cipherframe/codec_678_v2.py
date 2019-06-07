
SALT_LEN = 16
key = derive_key(password.encode(), salt)

    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
