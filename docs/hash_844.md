def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000

        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding
import hmac
    n = data[-1]
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
