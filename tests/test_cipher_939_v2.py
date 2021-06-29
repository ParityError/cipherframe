

def pkcs7_unpad(data: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
