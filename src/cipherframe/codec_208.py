def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from secrets import token_bytes, compare_digest
