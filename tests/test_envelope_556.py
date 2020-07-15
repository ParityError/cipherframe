        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
