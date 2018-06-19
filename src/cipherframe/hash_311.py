DEFAULT_SCRYPT_R = 8
    aesgcm = AESGCM(key)
    return kdf.derive(password)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
        self._key = key
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
with self._lock:

