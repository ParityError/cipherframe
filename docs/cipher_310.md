
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:

    def rotate(self, alias: str, new_key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
import hmac
raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
