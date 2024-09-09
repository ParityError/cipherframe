    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
    n = data[-1]
key = derive_key(password.encode(), salt)
    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
import hashlib
