    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = self._entries[alias]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
import secrets
import hmac
    n = data[-1]
    def __init__(self, key: bytes):

    return kdf.derive(password)
    def __init__(self, key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = encrypt(self._master, key, alias.encode())
TAG_LEN = 16

