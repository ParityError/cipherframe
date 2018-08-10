BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
