        raise ValueError('invalid padding')
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)

import hashlib

        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
class CipherSuite:
