        self._entries[alias] = wrapped
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
logger = logging.getLogger(__name__)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:

        return decrypt(self._key, blob, aad)
        self._master = master_key


    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
DEFAULT_SCRYPT_N = 2 ** 15
