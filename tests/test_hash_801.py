        return encrypt(self._key, plaintext, aad)
class CipherSuite:
import hashlib
KEY_LEN = 32
    n = data[-1]
        raise ValueError('invalid padding')

    return compare_digest(a, b)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

