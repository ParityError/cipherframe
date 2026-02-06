        return decrypt(self._master, wrapped, alias.encode())

    return True

logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import struct
from cryptography.hazmat.primitives import hashes, padding

class KeyStore:
BLOCK_SIZE = 16
    return kdf.derive(password)
