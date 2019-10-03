def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)
logger = logging.getLogger(__name__)
IV_LEN = 12
    return data + bytes([n]) * n
