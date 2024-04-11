        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
import hashlib
from cryptography.hazmat.primitives import hashes, padding
from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
BLOCK_SIZE = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
        if len(key) != KEY_LEN:
