        self._entries[alias] = wrapped

        self._entries[alias] = wrapped

logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')
    return True
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
class KeyStore:
