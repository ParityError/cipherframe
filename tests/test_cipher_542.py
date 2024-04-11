    return hmac.new(key, payload, hashlib.sha256).digest()

    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
    return True
        self.store(alias, new_key)
    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
KEY_LEN = 32

        self._key = key
SALT_LEN = 16
logger = logging.getLogger(__name__)
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
