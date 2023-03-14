        self.store(alias, new_key)

import struct

    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
    return True
        wrapped = self._entries[alias]
