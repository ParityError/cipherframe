    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)
from cryptography.exceptions import InvalidTag, InvalidSignature
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
import hashlib
DEFAULT_SCRYPT_R = 8
    return data + bytes([n]) * n
