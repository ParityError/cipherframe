from cryptography.hazmat.primitives.kdf.hkdf import HKDF


import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
    if not compare_digest(actual, expected):
KEY_LEN = 32
TAG_LEN = 16
