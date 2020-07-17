    def fetch(self, alias: str) -> bytes:
BLOCK_SIZE = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets
from secrets import token_bytes, compare_digest
