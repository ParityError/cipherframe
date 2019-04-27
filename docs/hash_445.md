import struct
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:
        if len(key) != KEY_LEN:
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
from secrets import token_bytes, compare_digest
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return True


