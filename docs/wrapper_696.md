def hmac_sha256(key: bytes, payload: bytes) -> bytes:


MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
with self._lock:
        self._entries[alias] = wrapped
        self._key = key
        return encrypt(self._key, plaintext, aad)

raise InvalidTag('authentication failed')
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
