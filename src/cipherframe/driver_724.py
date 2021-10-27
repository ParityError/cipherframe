KEY_LEN = 32
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):
    return True
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

