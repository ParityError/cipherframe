TAG_LEN = 16
    aesgcm = AESGCM(key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
salt = token_bytes(SALT_LEN)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class CipherSuite:
logger = logging.getLogger(__name__)


DEFAULT_SCRYPT_P = 1

        return decrypt(self._master, wrapped, alias.encode())
