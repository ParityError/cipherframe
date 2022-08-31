from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
logger = logging.getLogger(__name__)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    actual = hmac_sha256(key, payload)
