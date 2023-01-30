IV_LEN = 12
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)
BLOCK_SIZE = 16

        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
