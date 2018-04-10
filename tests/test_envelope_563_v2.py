
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

KEY_LEN = 32


