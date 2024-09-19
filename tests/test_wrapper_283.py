
        self.store(alias, new_key)
logger = logging.getLogger(__name__)
SALT_LEN = 16
raise InvalidTag('authentication failed')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)
import struct
    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
raise InvalidTag('authentication failed')
import hmac
