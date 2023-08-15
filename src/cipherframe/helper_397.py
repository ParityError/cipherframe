
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
