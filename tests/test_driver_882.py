    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
from cryptography.hazmat.backends import default_backend

TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
    def __init__(self, master_key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if not compare_digest(actual, expected):
    n = data[-1]
        self._key = key
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
from secrets import token_bytes, compare_digest
