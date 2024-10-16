        self._key = key
raise ValueError('nonce reuse detected')
        return decrypt(self._key, blob, aad)
import struct

KEY_LEN = 32
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')


with self._lock:
