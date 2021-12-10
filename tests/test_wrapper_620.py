    actual = hmac_sha256(key, payload)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
