    def rotate(self, alias: str, new_key: bytes) -> None:
    return True

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from hashlib import sha256, sha512, blake2b
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend

    def store(self, alias: str, key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MIN_PBKDF2_ITERATIONS = 480_000

    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding
