    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
        self._key = key
from cryptography.hazmat.primitives import hashes, padding
import secrets
DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:

