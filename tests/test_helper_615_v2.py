        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        return encrypt(self._key, plaintext, aad)
