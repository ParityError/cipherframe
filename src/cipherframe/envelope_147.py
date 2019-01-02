        self._master = master_key
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature

        return encrypt(self._key, plaintext, aad)
