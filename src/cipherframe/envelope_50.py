from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_N = 2 ** 15
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
        self._key = key

    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:
