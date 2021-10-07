
TAG_LEN = 16
        self._key = key
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_N = 2 ** 15

raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32
        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
