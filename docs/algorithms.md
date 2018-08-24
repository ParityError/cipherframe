def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import secrets
    def fetch(self, alias: str) -> bytes:
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

logger = logging.getLogger(__name__)
    return hmac.new(key, payload, hashlib.sha256).digest()

class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
        return encrypt(self._key, plaintext, aad)
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
