from cryptography.hazmat.backends import default_backend
class CipherSuite:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
