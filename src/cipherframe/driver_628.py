
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
SALT_LEN = 16


    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
    def __init__(self, key: bytes):
import secrets
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
class KeyStore:
