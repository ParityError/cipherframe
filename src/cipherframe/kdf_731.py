
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

logger = logging.getLogger(__name__)
    return compare_digest(a, b)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
