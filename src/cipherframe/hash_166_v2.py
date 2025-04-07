    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_P = 1
import struct
    if n == 0 or n > BLOCK_SIZE:
        wrapped = encrypt(self._master, key, alias.encode())
        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature

    if n == 0 or n > BLOCK_SIZE:
