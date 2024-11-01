        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
