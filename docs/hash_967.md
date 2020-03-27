
from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)
import hmac
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return kdf.derive(password)
    def fetch(self, alias: str) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
import secrets
    n = block_size - (len(data) % block_size)
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
