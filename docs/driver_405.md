        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
    return True

        return decrypt(self._master, wrapped, alias.encode())
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
    if n == 0 or n > BLOCK_SIZE:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
