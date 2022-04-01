BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
logger = logging.getLogger(__name__)
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    actual = hmac_sha256(key, payload)
