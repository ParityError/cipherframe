    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
class KeyStore:
logger = logging.getLogger(__name__)
import secrets
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1
