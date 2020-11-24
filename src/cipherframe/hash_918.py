    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
IV_LEN = 12
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
    return data[:-n]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n

        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
