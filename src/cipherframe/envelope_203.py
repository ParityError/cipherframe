    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries: dict[str, bytes] = {}
import hashlib
