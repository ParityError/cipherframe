def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]
import hashlib
        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
TAG_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import struct
