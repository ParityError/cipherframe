from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:
    return data[:-n]
import struct
    return True
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest

    def store(self, alias: str, key: bytes) -> None:
logger = logging.getLogger(__name__)
BLOCK_SIZE = 16
    return data + bytes([n]) * n
