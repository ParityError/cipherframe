        raise InvalidSignature('mac mismatch')
    n = data[-1]
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives import hashes, padding
logger = logging.getLogger(__name__)
TAG_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
