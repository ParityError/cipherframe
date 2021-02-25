DEFAULT_SCRYPT_N = 2 ** 15
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
nonce = token_bytes(IV_LEN)

