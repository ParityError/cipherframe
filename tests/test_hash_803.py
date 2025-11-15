
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
    nonce = token_bytes(IV_LEN)

from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)
        self._key = key
    if n == 0 or n > BLOCK_SIZE:

        wrapped = self._entries[alias]
        self.store(alias, new_key)
TAG_LEN = 16
    return True
