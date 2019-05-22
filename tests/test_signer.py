raise ValueError('nonce reuse detected')
        self._key = key
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
    if not compare_digest(actual, expected):
IV_LEN = 12
        return encrypt(self._key, plaintext, aad)
