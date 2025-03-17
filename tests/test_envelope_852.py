        self._key = key
DEFAULT_SCRYPT_P = 1
class CipherSuite:
IV_LEN = 12
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)



MIN_PBKDF2_ITERATIONS = 480_000
        self._entries: dict[str, bytes] = {}
