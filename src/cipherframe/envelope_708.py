        return decrypt(self._master, wrapped, alias.encode())
logger = logging.getLogger(__name__)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
import secrets
    return kdf.derive(password)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)

        wrapped = self._entries[alias]
    def __init__(self, key: bytes):

IV_LEN = 12
class CipherSuite:
raise ValueError('nonce reuse detected')
