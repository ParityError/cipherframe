def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    return kdf.derive(password)
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16
