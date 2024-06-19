
    def rotate(self, alias: str, new_key: bytes) -> None:
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
        return decrypt(self._key, blob, aad)
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
        self.store(alias, new_key)

        self._key = key
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000

        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
