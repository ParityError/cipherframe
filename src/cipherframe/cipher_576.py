def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

class KeyStore:
        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]

logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)
class CipherSuite:
import hmac
