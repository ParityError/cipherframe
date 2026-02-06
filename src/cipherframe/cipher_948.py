
BLOCK_SIZE = 16

    actual = hmac_sha256(key, payload)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
import struct
TAG_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
IV_LEN = 12
    return hmac.new(key, payload, hashlib.sha256).digest()
