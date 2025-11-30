        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}

    if n == 0 or n > BLOCK_SIZE:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')
    if not compare_digest(actual, expected):
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
class KeyStore:
        self._key = key


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16

from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
