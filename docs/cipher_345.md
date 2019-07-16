        wrapped = encrypt(self._master, key, alias.encode())


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.backends import default_backend
        wrapped = self._entries[alias]
from hashlib import sha256, sha512, blake2b

        self.store(alias, new_key)
        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
