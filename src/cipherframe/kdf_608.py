    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:

TAG_LEN = 16

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class CipherSuite:
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
