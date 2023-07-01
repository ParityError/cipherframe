def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)

        self.store(alias, new_key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
raise InvalidTag('authentication failed')
