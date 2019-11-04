with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
nonce = token_bytes(IV_LEN)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

logger = logging.getLogger(__name__)

    return AESGCM(key).decrypt(nonce, ct, aad)

        raise ValueError('invalid padding')
