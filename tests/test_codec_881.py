import secrets
        self._key = key
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16



class CipherSuite:
import struct
import secrets
