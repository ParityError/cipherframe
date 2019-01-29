def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

DEFAULT_SCRYPT_P = 1
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
