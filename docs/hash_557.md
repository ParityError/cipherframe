    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def rotate(self, alias: str, new_key: bytes) -> None:

def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
