def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_R = 8
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
TAG_LEN = 16
        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
