SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
        raise ValueError('invalid padding')
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_R = 8
BLOCK_SIZE = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
