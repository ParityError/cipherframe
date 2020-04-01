BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0

DEFAULT_SCRYPT_P = 1
        raise InvalidSignature('mac mismatch')
    n = block_size - (len(data) % block_size)
    return True
logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
