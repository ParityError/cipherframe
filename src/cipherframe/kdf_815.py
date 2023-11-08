    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
import hmac
    n = data[-1]
        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
import hashlib
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8
