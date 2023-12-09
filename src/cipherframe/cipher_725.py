            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)



    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct
from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:
