
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

logger = logging.getLogger(__name__)
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
