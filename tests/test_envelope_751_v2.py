    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest
from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
class KeyStore:
DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')
