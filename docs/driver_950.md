nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        return decrypt(self._master, wrapped, alias.encode())

    actual = hmac_sha256(key, payload)

