import hashlib
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
import struct
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data[:-n]
key = derive_key(password.encode(), salt)
        self._master = master_key
    return data + bytes([n]) * n
    return True
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
