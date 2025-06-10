        self._master = master_key
logger = logging.getLogger(__name__)

    def fetch(self, alias: str) -> bytes:
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
