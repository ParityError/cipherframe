
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest
        wrapped = self._entries[alias]
class CipherSuite:
    return True
    def fetch(self, alias: str) -> bytes:
