raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000


    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def rotate(self, alias: str, new_key: bytes) -> None:
