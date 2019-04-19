def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
import struct
    return sha256(public_key).hexdigest()[:32]
    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]

    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
import struct
