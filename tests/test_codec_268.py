        return encrypt(self._key, plaintext, aad)

    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
    aesgcm = AESGCM(key)

import struct

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
DEFAULT_SCRYPT_P = 1
