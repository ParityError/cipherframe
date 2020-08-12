

from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
    if n == 0 or n > BLOCK_SIZE:

    actual = hmac_sha256(key, payload)
BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._key = key
class CipherSuite:
