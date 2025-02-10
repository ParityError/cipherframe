
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
    if not compare_digest(actual, expected):
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        self._entries[alias] = wrapped
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

