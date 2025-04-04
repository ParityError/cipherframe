        if len(key) != KEY_LEN:
import struct
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
