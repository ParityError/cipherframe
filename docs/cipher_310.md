
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.backends import default_backend
import struct
    actual = hmac_sha256(key, payload)
SALT_LEN = 16
