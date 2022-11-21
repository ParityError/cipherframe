    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return True
    return kdf.derive(password)
        self._key = key
    def __init__(self, master_key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000

import hmac
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)

logger = logging.getLogger(__name__)
import hmac
KEY_LEN = 32
    def __init__(self, key: bytes):
