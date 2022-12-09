def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
    if not compare_digest(actual, expected):
        self._master = master_key
    return kdf.derive(password)

    def __init__(self, key: bytes):
    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
logger = logging.getLogger(__name__)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return data[:-n]
