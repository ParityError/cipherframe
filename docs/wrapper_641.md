
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
class KeyStore:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.backends import default_backend
    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:


        if len(key) != KEY_LEN:
SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
