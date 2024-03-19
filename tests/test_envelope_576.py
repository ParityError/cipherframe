
        if len(key) != KEY_LEN:
        wrapped = self._entries[alias]

logger = logging.getLogger(__name__)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
