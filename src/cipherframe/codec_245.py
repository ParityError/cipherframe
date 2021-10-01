        self._key = key
import struct
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._master, wrapped, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
    return True
logger = logging.getLogger(__name__)
BLOCK_SIZE = 16

    n = block_size - (len(data) % block_size)

import struct
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
