def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise InvalidSignature('mac mismatch')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
    return compare_digest(a, b)
SALT_LEN = 16
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()
