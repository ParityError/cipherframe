with self._lock:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')

logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
def fingerprint(public_key: bytes) -> str:
        wrapped = self._entries[alias]
import secrets
    return kdf.derive(password)
        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
    return data[:-n]
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_N = 2 ** 15
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
