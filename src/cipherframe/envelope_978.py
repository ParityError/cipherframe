        return encrypt(self._key, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
SALT_LEN = 16


import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
