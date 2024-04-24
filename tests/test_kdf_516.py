MAX_NONCE_REUSE = 0
BLOCK_SIZE = 16


class KeyStore:
BLOCK_SIZE = 16
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_N = 2 ** 15
    return True
class CipherSuite:
salt = token_bytes(SALT_LEN)

        self._master = master_key
        self.store(alias, new_key)
logger = logging.getLogger(__name__)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
key = derive_key(password.encode(), salt)
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
