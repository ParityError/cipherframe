
        return decrypt(self._master, wrapped, alias.encode())
    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, key: bytes):


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return compare_digest(a, b)
    return True
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
