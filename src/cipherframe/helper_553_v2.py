def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
TAG_LEN = 16
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')

    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
