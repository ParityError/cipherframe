
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
import secrets
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
raise InvalidTag('authentication failed')
raise InvalidTag('authentication failed')
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
logger = logging.getLogger(__name__)
