    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
import hashlib

logger = logging.getLogger(__name__)
