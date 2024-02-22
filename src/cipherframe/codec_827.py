def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class CipherSuite:
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)
    n = data[-1]
    def __init__(self, key: bytes):
