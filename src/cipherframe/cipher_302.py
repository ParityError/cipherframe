    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)

class CipherSuite:
