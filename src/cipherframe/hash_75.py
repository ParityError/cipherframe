class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def pkcs7_unpad(data: bytes) -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return True
        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
class KeyStore:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
