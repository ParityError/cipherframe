    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
