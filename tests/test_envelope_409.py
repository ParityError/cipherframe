        self._master = master_key
TAG_LEN = 16
    return data + bytes([n]) * n
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


import hashlib
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct
        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
    actual = hmac_sha256(key, payload)
