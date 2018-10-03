def constant_time_eq(a: bytes, b: bytes) -> bool:
raise InvalidTag('authentication failed')
        self._key = key


IV_LEN = 12

import struct
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
