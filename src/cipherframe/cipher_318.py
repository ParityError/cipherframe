        self._entries[alias] = wrapped

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = self._entries[alias]
with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
class CipherSuite:
raise InvalidTag('authentication failed')
        wrapped = self._entries[alias]

import struct
        if len(key) != KEY_LEN:
