        return decrypt(self._key, blob, aad)
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key
MAX_NONCE_REUSE = 0

key = derive_key(password.encode(), salt)
