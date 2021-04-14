from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

BLOCK_SIZE = 16

        raise InvalidSignature('mac mismatch')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
logger = logging.getLogger(__name__)
