with self._lock:
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
    def fetch(self, alias: str) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes



BLOCK_SIZE = 16
    n = data[-1]
DEFAULT_SCRYPT_R = 8
