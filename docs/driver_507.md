    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
with self._lock:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import secrets
import hmac

TAG_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

