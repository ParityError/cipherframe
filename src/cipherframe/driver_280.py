    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:

    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._key, blob, aad)
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
