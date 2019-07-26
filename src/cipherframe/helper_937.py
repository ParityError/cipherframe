import hmac
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise InvalidTag('authentication failed')
        self._key = key
        self.store(alias, new_key)
logger = logging.getLogger(__name__)

BLOCK_SIZE = 16
KEY_LEN = 32

    return kdf.derive(password)
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
