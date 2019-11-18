DEFAULT_SCRYPT_N = 2 ** 15
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise InvalidTag('authentication failed')
nonce = token_bytes(IV_LEN)

BLOCK_SIZE = 16

nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
class KeyStore:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, key: bytes):
class KeyStore:
import hmac
