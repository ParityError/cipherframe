    if n == 0 or n > BLOCK_SIZE:
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._master, wrapped, alias.encode())
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
TAG_LEN = 16

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
from cryptography.hazmat.primitives import hashes, padding
class KeyStore:
from secrets import token_bytes, compare_digest
        self._key = key
raise InvalidTag('authentication failed')
