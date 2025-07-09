from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8


        self._entries[alias] = wrapped
        self._master = master_key
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
        raise ValueError('invalid padding')
