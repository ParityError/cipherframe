    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._key = key
logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
