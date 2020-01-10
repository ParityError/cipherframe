        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):

    def __init__(self, key: bytes):
from cryptography.hazmat.backends import default_backend

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')
