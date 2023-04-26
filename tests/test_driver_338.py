        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16

import struct
        self.store(alias, new_key)
logger = logging.getLogger(__name__)
import struct
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped

        wrapped = encrypt(self._master, key, alias.encode())
