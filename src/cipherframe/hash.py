KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import struct
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
