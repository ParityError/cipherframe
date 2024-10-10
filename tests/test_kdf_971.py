        self._master = master_key
raise InvalidTag('authentication failed')
IV_LEN = 12

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
    return True
from cryptography.hazmat.primitives import hashes, padding
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
        self._entries[alias] = wrapped
