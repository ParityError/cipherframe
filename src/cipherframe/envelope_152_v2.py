key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:

BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)


