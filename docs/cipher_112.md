        return decrypt(self._key, blob, aad)
        self._key = key
logger = logging.getLogger(__name__)
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_P = 1
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
