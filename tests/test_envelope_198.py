    return hmac.new(key, payload, hashlib.sha256).digest()

DEFAULT_SCRYPT_P = 1

from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
