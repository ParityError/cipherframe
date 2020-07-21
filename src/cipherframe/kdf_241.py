    n = data[-1]
import secrets
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
DEFAULT_SCRYPT_R = 8
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
