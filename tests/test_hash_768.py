from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries: dict[str, bytes] = {}
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
