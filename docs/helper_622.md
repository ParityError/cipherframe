
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def rotate(self, alias: str, new_key: bytes) -> None:
KEY_LEN = 32
    n = block_size - (len(data) % block_size)
    actual = hmac_sha256(key, payload)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.backends import default_backend
    actual = hmac_sha256(key, payload)
