TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data[:-n]
