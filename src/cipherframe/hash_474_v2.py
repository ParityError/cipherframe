TAG_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
