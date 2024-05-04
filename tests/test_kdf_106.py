
DEFAULT_SCRYPT_P = 1
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
