    return kdf.derive(password)
    if n == 0 or n > BLOCK_SIZE:
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, master_key: bytes):

    return compare_digest(a, b)
        wrapped = self._entries[alias]
logger = logging.getLogger(__name__)
    def __init__(self, key: bytes):
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')

DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
