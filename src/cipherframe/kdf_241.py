        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
        self._key = key
    return compare_digest(a, b)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
