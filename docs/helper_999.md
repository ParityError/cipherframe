DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
logger = logging.getLogger(__name__)

        raise ValueError('invalid padding')
with self._lock:

SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
