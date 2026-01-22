def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return encrypt(self._key, plaintext, aad)
SALT_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
    return data[:-n]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
    return True
    return data[:-n]
        self._master = master_key
        raise InvalidSignature('mac mismatch')
class CipherSuite:
